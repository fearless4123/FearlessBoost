"""Reviewed settings beyond the base catalogue.

Every entry has a row in docs/SETTINGS_RESEARCH.md with its source, evidence and side effects.
Many targets were found through FR33THY's Ultimate scripts (MIT, see THIRD_PARTY_NOTICES.md).
"""

from __future__ import annotations

import os
import re

from .core.lasso import LassoRuleStep
from .core.model import Action, RegistryStep
from .core.steps import (BindingStep, BootNxStep, DefenderStep, FirewallStep, GamingPlanStep, InstallStep,
                         RemoveAppStep, RemoveEdgeStep, TaskStep)

HKCU, HKLM = "HKCU", "HKLM"
EXPLORER = r"Software\Microsoft\Windows\CurrentVersion\Explorer"
CONTROL = r"SYSTEM\CurrentControlSet\Control"
POLICIES = r"SOFTWARE\Policies\Microsoft"
DISPLAY_CLASS = "{4d36e968-e325-11ce-bfc1-08002be10318}"
NETWORK_CLASS = "{4d36e972-e325-11ce-bfc1-08002be10318}"
ENUM = r"SYSTEM\CurrentControlSet\Enum"
DEFENDER_TASKS = "\\Microsoft\\Windows\\Windows Defender\\"
CS2 = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Image File Execution Options\cs2.exe\PerfOptions"


# -- step builders ----------------------------------------------------------------

def windows_build(system) -> int:
    found = system.reg_get(HKLM, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion", "CurrentBuildNumber")
    return int(found[1]) if found else 0


def reg(*rows, build: int = 0):
    """Steps for fixed values: (hive, path, name, value[, type[, accepted values]]). ``build`` is the oldest Windows."""
    def steps(system):
        if build and windows_build(system) < build:
            return []
        return [RegistryStep(hive, path, name, rest[0] if rest else "REG_SZ" if isinstance(value, str)
                             else "REG_DWORD", value, *rest[1:]) for hive, path, name, value, *rest in rows]
    return steps


def _class_keys(system, device_class):
    root = f"{CONTROL}\\Class\\{device_class}"
    return [f"{root}\\{key}" for key in system.reg_subkeys(HKLM, root) if re.fullmatch(r"\d{4}", key)]


def _network_power(system):
    """Physical adapters only, and only options the driver already offers."""
    options = ("*EEE", "AdvancedEEE", "EEELinkAdvertisement", "EnableGreenEthernet", "GreenEthernet", "GigaLite",
               "PowerSavingMode", "ULPMode", "SipsEnabled", "S5WakeOnLan", "WakeOnLink", "*WakeOnMagicPacket",
               "*WakeOnPattern", "*ModernStandbyWoLMagicPacket", "WakeOnMagicPacketFromS5")
    steps = []
    for key in _class_keys(system, NETWORK_CLASS):
        bus = system.reg_get(HKLM, key, "ComponentId")
        if not bus or not str(bus[1]).upper().startswith(("PCI\\", "USB\\")):
            continue
        # 24 = Windows may neither switch the adapter off nor let it wake the computer.
        steps.append(RegistryStep(HKLM, key, "PnPCapabilities", "REG_DWORD", 24))
        for name in options:
            found = system.reg_get(HKLM, key, name)
            if found and found[0] == "REG_SZ":
                steps.append(RegistryStep(HKLM, key, name, "REG_SZ", "0"))
    return steps


def _device_power(system):
    """USB and HID devices, and only values that already exist."""
    names = ("EnhancedPowerManagementEnabled", "SelectiveSuspendEnabled", "SelectiveSuspendOn", "WaitWakeEnabled")
    steps = []
    for bus in ("USB", "HID"):
        for device in system.reg_subkeys(HKLM, f"{ENUM}\\{bus}"):
            for instance in system.reg_subkeys(HKLM, f"{ENUM}\\{bus}\\{device}"):
                key = f"{ENUM}\\{bus}\\{device}\\{instance}\\Device Parameters"
                for name in names:
                    found = system.reg_get(HKLM, key, name)
                    if found and found[0] == "REG_DWORD":
                        steps.append(RegistryStep(HKLM, key, name, "REG_DWORD", 0))
                    elif found and found[0] == "REG_BINARY":
                        steps.append(RegistryStep(HKLM, key, name, "REG_BINARY", "00"))
    return steps


def _nvidia_p0(system):
    steps = []
    for key in _class_keys(system, DISPLAY_CLASS):
        provider = system.reg_get(HKLM, key, "ProviderName")
        if provider and provider[1] == "NVIDIA":
            steps.append(RegistryStep(HKLM, key, "DisableDynamicPstate", "REG_DWORD", 1))
    return steps


def _msi_mode(system):
    steps = []
    for device in system.reg_subkeys(HKLM, f"{ENUM}\\PCI"):
        for instance in system.reg_subkeys(HKLM, f"{ENUM}\\PCI\\{device}"):
            key = f"{ENUM}\\PCI\\{device}\\{instance}"
            kind = system.reg_get(HKLM, key, "ClassGUID")
            if kind and str(kind[1]).lower() == DISPLAY_CLASS:
                steps.append(RegistryStep(HKLM, key + r"\Device Parameters\Interrupt Management"
                                          r"\MessageSignaledInterruptProperties", "MSISupported", "REG_DWORD", 1))
    return steps


def _tcp_acknowledge(system):
    """Adapters that have an address."""
    root = r"SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces"
    steps = []
    for key in system.reg_subkeys(HKLM, root):
        path = f"{root}\\{key}"
        values = system.reg_values(HKLM, path)
        fixed = values.get("IPAddress") or [""]
        address = values.get("DhcpIPAddress") or (fixed[0] if isinstance(fixed, list) else fixed)
        if address and address != "0.0.0.0":
            steps += [RegistryStep(HKLM, path, name, "REG_DWORD", 1) for name in ("TcpAckFrequency", "TCPNoDelay")]
    return steps


def _ipv4_only(system):
    wanted = ("ms_tcpip6", "ms_lldp", "ms_lltdio", "ms_rspndr", "ms_server", "ms_msclient", "ms_pacer")
    return [BindingStep(adapter, part) for adapter, parts in system.bindings().items()
            for part in wanted if part in parts]


def _gaming_plan(system):
    return [GamingPlanStep(
        source="e9a42b02-d5df-448d-aa00-03f14749eb61",  # Ultimate Performance: part of Windows, but hidden
        guid="fea41e55-b005-4a11-9ad5-1f0b00571e55",
        name="FearlessBoost gaming",
        ac_values=(("2a737441-1930-4402-8d77-b2bebba308a3", "48e6b7a6-50f5-4782-a5d4-53bb8f07e226", 0),  # USB suspend
                   ("501a4d13-42af-4429-9fd1-a8218c268e20", "ee12f906-d277-404b-b6da-e5fa1a576df5", 0)),  # PCIe ASPM
        accept=("Ultimate Performance", "Nihai Performans", "Bitsum Highest Performance"))]


def _runtimes(system):
    if not system.winget_available():
        return []
    steps = []
    for year, pattern in (("2005", "2005"), ("2008", "2008"), ("2010", "2010"), ("2012", "2012"), ("2013", "2013"),
                          ("2015+", "(?:2015|2017|2019|2022|v14)")):
        for arch, rest in (("x86", r"(?!.*x64)"), ("x64", r".*x64")):
            steps.append(InstallStep(f"Microsoft.VCRedist.{year}.{arch}", display=rf"Visual C\+\+ {pattern}\b{rest}"))
    return steps


def _process_lasso(system):
    return [InstallStep("BitSum.ProcessLasso", display=r"^Process Lasso")] if system.winget_available() else []


def _process_lasso_cs2(system):
    if not system.lasso_path():
        return []
    game, plan = "cs2.exe", "Bitsum Highest Performance"
    rules = [("DefaultPriorities", game, 2, "high"), ("ThreadPriorityBoosts", game, 1, "1"),
             ("DefaultIOPriorities", game, 2, "3"), ("DefaultGPUPriorities", game, 2, "2"),
             ("DefaultMemoryPriorities", game, 2, "5"), ("EfficiencyMode", game, 2, "0"),
             ("DefaultPowerSchemes", game, 1, plan), ("StartWithPowerPlan", "", 0, plan)]
    processors = os.cpu_count() or 0
    if 8 <= processors <= 64:  # with fewer, the game needs every processor; above 64 Windows uses groups
        rules.append(("DefaultAffinitiesEx", game, 3, f"0,1-{processors - 1}"))
    return [LassoRuleStep(*rule) for rule in rules]


# Preinstalled apps without an entry of their own. A fixed list, because "everything from Microsoft"
# would also match the Linux subsystem with its files, runtimes, Visual Studio Code or Minecraft.
MORE_APPS = (
    "Microsoft.Microsoft3DViewer", "Microsoft.MSPaint", "Microsoft.Print3D", "Microsoft.SkypeApp",
    "Microsoft.OneConnect", "Microsoft.Messaging", "Microsoft.Wallet", "Microsoft.XboxApp",
    "Microsoft.XboxSpeechToTextOverlay", "Microsoft.ZuneMusic", "Microsoft.WindowsAlarms", "Microsoft.WindowsCamera",
    "Microsoft.WindowsSoundRecorder", "microsoft.windowscommunicationsapps", "Microsoft.Office.OneNote",
    "Microsoft.Whiteboard", "Microsoft.BingFinance", "Microsoft.BingSports", "Microsoft.StartExperiencesApp",
    "Microsoft.WidgetsPlatformRuntime", "MicrosoftTeams")


def _all_apps(system):
    names = (*APPS.values(), "Microsoft.XboxGamingOverlay", *MORE_APPS)
    installed = system.apps()
    return [RemoveAppStep(name) for name in names if installed.get(name, True)]


def _defender_tasks(system):
    return [TaskStep(DEFENDER_TASKS, name) for name in system.tasks(DEFENDER_TASKS)]


# -- catalogue --------------------------------------------------------------------

def act(id, title, summary, benefit, risk, category, steps, admin=True, **more) -> Action:
    return Action(id=id, title=title, summary=summary, benefit=benefit, risk=risk, category=category, steps=steps,
                  requires_admin=admin, **more)


OPTIONAL = {"tier": "optional"}
RISKY = {"tier": "risky", "risk_level": "high"}
LESS_NOISE = "Fewer interruptions and less background activity."
NO_FPS = "No measurable effect on games is expected."
COMFORT = "Personal preference."
WEAKER = "This lowers the protection of the computer. "

RECOMMENDED = [
    act("power.gaming_plan", "Use a separate gaming power plan",
        "Creates a copy of Windows' Ultimate Performance plan, turns off USB suspend and PCIe power saving while "
        "plugged in, and activates it. An active Bitsum Highest Performance plan is left as it is.",
        "Shorter wake-up delays for the processor and devices.",
        "Higher power use, heat and fan noise. Not recommended on battery.", "Power", _gaming_plan, admin=False,
        risk_level="medium", conflicts=("power.high_performance",)),
    act("windows.background_apps", "Stop Store apps from running in the background",
        "Blocks background work of Store apps by policy.", LESS_NOISE,
        "Store apps such as mail or chat show notifications only while they are open.", "Windows",
        reg((HKLM, POLICIES + r"\Windows\AppPrivacy", "LetAppsRunInBackground", 2)), risk_level="medium"),
    act("windows.widgets", "Turn off Widgets", "Disables the Widgets board and its background process by policy.",
        LESS_NOISE, "News and weather on the taskbar are no longer available.", "Windows",
        reg((HKLM, POLICIES + r"\Dsh", "AllowNewsAndInterests", 0), build=22000)),
    act("windows.copilot", "Turn off Windows Copilot",
        "Disables the built-in Copilot panel by policy. The separate Copilot app is under Apps.", LESS_NOISE,
        "The Copilot panel no longer opens. Newer Windows versions may ignore this policy.", "Windows",
        reg((HKCU, r"Software\Policies\Microsoft\Windows\WindowsCopilot", "TurnOffWindowsCopilot", 1),
            (HKLM, POLICIES + r"\Windows\WindowsCopilot", "TurnOffWindowsCopilot", 1))),
    act("windows.edge_background", "Stop Edge from running in the background",
        "Turns off Startup boost and background mode of Microsoft Edge by policy.",
        "Edge uses no memory while it is closed.",
        "Edge opens a little slower and shows that it is managed by an organization.", "Windows",
        reg((HKLM, POLICIES + r"\Edge", "StartupBoostEnabled", 0),
            (HKLM, POLICIES + r"\Edge", "BackgroundModeEnabled", 0))),
    act("windows.pointer_precision", "Turn off Enhance pointer precision",
        "Turns off mouse acceleration, so the same hand movement always moves the pointer the same distance.",
        "Consistent aim in games that do not use raw input.", "The pointer feels different at first.", "Windows",
        reg((HKCU, r"Control Panel\Mouse", "MouseSpeed", "0"), (HKCU, r"Control Panel\Mouse", "MouseThreshold1", "0"),
            (HKCU, r"Control Panel\Mouse", "MouseThreshold2", "0")), admin=False, restart="sign-in"),
    act("windows.visual_effects", "Reduce animations and transparency",
        "Turns off window and taskbar animations and the transparency effect.",
        "Windows feels quicker. " + NO_FPS, COMFORT, "Windows",
        reg((HKCU, r"Control Panel\Desktop\WindowMetrics", "MinAnimate", "0"),
            (HKCU, EXPLORER + r"\Advanced", "TaskbarAnimations", 0),
            (HKCU, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize", "EnableTransparency", 0)),
        admin=False, restart="sign-in"),
    act("windows.context_menu", "Use the classic context menu",
        "Shows the full right-click menu directly on Windows 11.", "One click less. " + NO_FPS, COMFORT, "Windows",
        reg((HKCU, r"Software\Classes\CLSID\{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}\InprocServer32", "", ""),
            build=22000), admin=False, restart="sign-in"),
    act("network.adapter_power", "Turn off network adapter power saving",
        "Turns off energy-efficient Ethernet, similar driver options and wake-up on physical adapters. "
        "Only options the driver already offers are changed.",
        "Avoids wake-up delays and rare link drops. It does not shorten the route to a game server.",
        "Slightly higher power use. Wake-on-LAN stops working.", "Network",
        _network_power, restart="restart", risk_level="medium"),
    act("network.delivery_optimization", "Do not share updates with other computers",
        "Updates still arrive from Microsoft. Only exchanging them with other computers is turned off.",
        "No upload traffic for updates while you play.",
        "Several computers at home each download updates themselves.", "Network",
        reg((HKLM, POLICIES + r"\Windows\DeliveryOptimization", "DODownloadMode", 0))),
    act("privacy.suggestions", "Turn off suggestions and ads in Windows",
        "Stops tips, suggested apps, automatic installation of promoted apps and setup reminders.", LESS_NOISE,
        "Windows no longer shows tips.", "Privacy",
        reg(*[(HKCU, r"Software\Microsoft\Windows\CurrentVersion\ContentDeliveryManager", name, 0) for name in (
            "SilentInstalledAppsEnabled", "SystemPaneSuggestionsEnabled", "SoftLandingEnabled",
            "SubscribedContent-310093Enabled", "SubscribedContent-338388Enabled", "SubscribedContent-338389Enabled",
            "SubscribedContent-338393Enabled", "SubscribedContent-353694Enabled", "SubscribedContent-353696Enabled")],
            (HKCU, EXPLORER + r"\Advanced", "Start_IrisRecommendations", 0),
            (HKCU, EXPLORER + r"\Advanced", "ShowSyncProviderNotifications", 0),
            (HKCU, r"Software\Microsoft\Windows\CurrentVersion\UserProfileEngagement",
             "ScoobeSystemSettingEnabled", 0)), admin=False),
    act("privacy.personalisation", "Turn off advertising ID and tailored experiences",
        "Stops apps and Windows from using activity data for personalised ads and offers.",
        "Less data is shared. " + NO_FPS, "Ads and tips become generic.", "Privacy",
        reg((HKCU, r"Software\Microsoft\Windows\CurrentVersion\AdvertisingInfo", "Enabled", 0),
            (HKCU, r"Software\Microsoft\Windows\CurrentVersion\Privacy",
             "TailoredExperiencesWithDiagnosticDataEnabled", 0),
            (HKCU, r"Software\Microsoft\Siuf\Rules", "NumberOfSIUFInPeriod", 0)), admin=False),
    act("privacy.diagnostics", "Send only required diagnostic data",
        "Limits Windows diagnostic data to the required level by policy.", "Less data is shared. " + NO_FPS,
        "Windows Settings shows that this is managed by an organization. Insider builds need optional data.",
        "Privacy", reg((HKLM, POLICIES + r"\Windows\DataCollection", "AllowTelemetry", 1, "REG_DWORD", (0,)))),
]

EXTRA = [
    act("graphics.msi_mode", "Use message-signaled interrupts for graphics cards",
        "Sets MSI mode for display adapters. Current drivers usually choose this themselves.",
        "Can lower interrupt delay on older drivers.",
        "If a driver does not support it, the screen may stay black until you undo it in safe mode.", "Graphics",
        _msi_mode, restart="restart", risk_level="high", **OPTIONAL),
    act("graphics.nvidia_p0", "Keep NVIDIA cards at full clock speed",
        "Turns off dynamic performance states. NVIDIA does not document this value.",
        "Can remove clock changes in light games. No controlled FPS measurement was found.",
        "Much higher idle power use, heat and fan noise.", "Graphics", _nvidia_p0, restart="restart",
        risk_level="high", **OPTIONAL),
    act("graphics.visual_c", "Install Visual C++ runtimes",
        "Installs the missing 2005 to 2022 runtimes from Microsoft through winget.",
        "Older games start without missing DLL errors. " + NO_FPS,
        "Downloads files and accepts the Microsoft licence terms. The oldest versions no longer get updates.",
        "Graphics", _runtimes, **OPTIONAL),
    act("games.timer_requests", "Let timer requests apply system-wide",
        "Restores the older behaviour in which one program's timer resolution applies to all. Tools such as ISLC "
        "need this on Windows 11 to affect a game.",
        "Steadier frame pacing in some games. Many games already set their own timer.", "Higher power use.", "Games",
        reg((HKLM, CONTROL + r"\Session Manager\kernel", "GlobalTimerResolutionRequests", 1), build=22000),
        restart="restart", risk_level="medium", **OPTIONAL),
    act("games.scheduler_reserve", "Reserve less processor time for background work",
        "Sets SystemResponsiveness to 10%, the lowest value Windows honours. The default is 20%.",
        "Can help games that use the multimedia scheduler. The effect is usually small.",
        "Background work may take longer under full load.", "Games",
        reg((HKLM, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\Multimedia\SystemProfile",
             "SystemResponsiveness", 10)), restart="restart", **OPTIONAL),
    act("games.cs2_priority", "Start Counter-Strike 2 with high priority",
        "Windows starts cs2.exe with high processor priority. No other program is needed.",
        "Can help when background programs load the processor.",
        "May cause stutter on processors with few cores. Do not combine it with a Process Lasso rule.", "Games",
        reg((HKLM, CS2, "CpuPriorityClass", 3)), risk_level="medium",
        conflicts=("games.process_lasso_cs2",), **OPTIONAL),
    act("games.process_lasso", "Install Process Lasso",
        "Installs Bitsum's Process Lasso through winget. It keeps per-game rules for priority, processor cores and "
        "power plan.",
        "Keeps game rules in force and holds back busy background programs.",
        "Another company's program that starts with Windows. You accept its licence terms.", "Games",
        _process_lasso, **OPTIONAL),
    act("games.process_lasso_cs2", "Set Process Lasso rules for Counter-Strike 2",
        "Sets high processor and I/O priority, leaves out processor 0, turns off efficiency mode and uses the Bitsum "
        "Highest Performance plan. Rules for other programs stay as they are. Process Lasso must be installed.",
        "Can give steadier frame times when background programs are busy. The effect varies by system.",
        "Exit Process Lasso from its tray icon first. If you see stutter or crashes, undo this.", "Games",
        _process_lasso_cs2, conflicts=("games.cs2_priority",), **OPTIONAL),
    act("games.capture", "Turn off Game Bar recording",
        "Turns off background recording and the controller shortcut of Xbox Game Bar.",
        "Less work for the graphics card if recording was on.",
        "Clips and screenshots with Game Bar stop working.", "Games",
        reg((HKCU, r"System\GameConfigStore", "GameDVR_Enabled", 0),
            (HKCU, r"Software\Microsoft\Windows\CurrentVersion\GameDVR", "AppCaptureEnabled", 0),
            (HKCU, r"Software\Microsoft\GameBar", "UseNexusForGameBarEnabled", 0)), admin=False, **OPTIONAL),
    act("games.mouse_throttle", "Keep the full mouse rate for background windows",
        "Windows 11 limits raw mouse input for programs in the background. This turns the limit off.",
        "Useful for overlays and streaming tools that read the mouse.",
        "A very fast mouse can load the processor more.", "Games",
        reg((HKCU, r"Control Panel\Mouse", "RawMouseThrottleEnabled", 0), build=22000), admin=False,
        restart="sign-in", **OPTIONAL),
    act("games.accessibility_keys", "Turn off the Sticky Keys shortcuts",
        "Pressing Shift five times no longer opens a prompt. The features stay available in Windows Settings.",
        "No prompt in the middle of a game.", "Accessibility features must be turned on in Windows Settings.", "Games",
        reg((HKCU, r"Control Panel\Accessibility\StickyKeys", "Flags", "506", "REG_SZ", ("2",)),
            (HKCU, r"Control Panel\Accessibility\ToggleKeys", "Flags", "58", "REG_SZ", ("34",)),
            (HKCU, r"Control Panel\Accessibility\Keyboard Response", "Flags", "122", "REG_SZ", ("2",))), admin=False,
        restart="sign-in", **OPTIONAL),
    act("network.prefer_ipv4", "Prefer IPv4 over IPv6",
        "Uses Microsoft's supported setting. IPv6 stays available.",
        "Helps only if your IPv6 route is slower than IPv4.", "Can be slower if your IPv6 route is the better one.",
        "Network", reg((HKLM, r"SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters", "DisabledComponents", 0x20)),
        restart="restart", **OPTIONAL),
    act("network.tcp_acknowledge", "Send TCP acknowledgements at once",
        "Turns off delayed acknowledgement and Nagle's algorithm on active adapters.",
        "Can lower delay in games that use TCP. Most shooters use UDP and are not affected.",
        "More small packets. Downloads may be slightly slower.", "Network", _tcp_acknowledge, restart="restart",
        **OPTIONAL),
    act("power.devices", "Turn off USB device power saving and wake-up",
        "Stops Windows from suspending USB and input devices. Only values that already exist are changed.",
        "Avoids wake-up delays of mice, keyboards and audio devices.",
        "Higher power use. Mouse and keyboard may no longer wake the computer.", "Power", _device_power,
        restart="restart", risk_level="medium", **OPTIONAL),
    act("windows.theme_black", "Use a dark theme with black accents",
        "Turns on dark mode and sets a near-black accent colour.", NO_FPS, COMFORT, "Appearance",
        reg(*[(HKCU, r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize", name, value) for name, value in (
            ("AppsUseLightTheme", 0), ("SystemUsesLightTheme", 0), ("ColorPrevalence", 1))],
            (HKCU, EXPLORER + r"\Accent", "StartColorMenu", 0), (HKCU, EXPLORER + r"\Accent", "AccentColorMenu", 0)),
        admin=False,  # Windows derives the window colours from these and rewrites them itself
        restart="sign-in", **OPTIONAL),
    act("windows.background_black", "Use a plain black desktop background",
        "Removes the wallpaper and sets the background colour to black.", NO_FPS, COMFORT, "Appearance",
        reg((HKCU, r"Control Panel\Desktop", "Wallpaper", ""), (HKCU, r"Control Panel\Colors", "Background", "0 0 0")),
        admin=False, restart="sign-in", **OPTIONAL),
    act("windows.sign_in_plain", "Use a plain sign-in screen",
        "Shows a solid colour instead of the picture and blur on the sign-in screen.", NO_FPS, COMFORT, "Appearance",
        reg((HKLM, POLICIES + r"\Windows\System", "DisableLogonBackgroundImage", 1),
            (HKLM, POLICIES + r"\Windows\System", "DisableAcrylicBackgroundOnLogon", 1)), **OPTIONAL),
    act("windows.file_extensions", "Show file name extensions", "Shows endings such as .exe and .txt in Explorer.",
        "Makes disguised files easier to spot. " + NO_FPS, COMFORT, "Windows",
        reg((HKCU, EXPLORER + r"\Advanced", "HideFileExt", 0)), admin=False, restart="sign-in", **OPTIONAL),
    act("windows.store_updates", "Stop automatic Store app updates",
        "Store apps update only when you do it yourself.", "No app downloads while you play.",
        "Apps, including security fixes for them, stay old until you update them.", "Windows",
        reg((HKLM, POLICIES + r"\WindowsStore", "AutoDownload", 2)), risk_level="medium", **OPTIONAL),
    act("windows.search_web", "Turn off web results in Start",
        "Start searches only apps, settings and files on this computer.", LESS_NOISE,
        "Web suggestions no longer appear in Start.", "Windows",
        reg((HKCU, r"Software\Policies\Microsoft\Windows\Explorer", "DisableSearchBoxSuggestions", 1)),
        restart="sign-in", **OPTIONAL),
    act("windows.remote_assistance", "Turn off Remote Assistance",
        "Others can no longer be invited to control this computer with this old feature.",
        "One entry point less. " + NO_FPS, "Remote Assistance invitations stop working. Quick Assist is separate.",
        "Security", reg((HKLM, CONTROL + r"\Remote Assistance", "fAllowToGetHelp", 0)), **OPTIONAL),
    act("privacy.recall", "Turn off Recall snapshots", "Blocks saving of screen snapshots by policy on Copilot+ PCs.",
        "Less data is stored. " + NO_FPS, "Recall can no longer search earlier activity.", "Privacy",
        reg((HKLM, POLICIES + r"\Windows\WindowsAI", "DisableAIDataAnalysis", 1), build=26100), **OPTIONAL),
    act("security.memory_integrity", "Turn on Memory Integrity",
        "Turns on hypervisor-protected code integrity (HVCI). This is a security setting.",
        "Stronger protection against harmful drivers. Some anti-cheat systems require it.",
        "It can lower game performance. Old drivers may stop working.", "Security",
        reg((HKLM, CONTROL + r"\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity", "Enabled", 1)),
        restart="restart", risk_level="medium", conflicts=("risky.memory_integrity_off",), **OPTIONAL),
]

APPS = {
    "Clipchamp": "Clipchamp.Clipchamp", "Bing Search": "Microsoft.BingSearch", "News": "Microsoft.BingNews",
    "Weather": "Microsoft.BingWeather", "Copilot": "Microsoft.Copilot", "Cortana": "Microsoft.549981C3F5F10",
    "Dev Home": "Microsoft.Windows.DevHome", "Family": "MicrosoftCorporationII.MicrosoftFamily",
    "Feedback Hub": "Microsoft.WindowsFeedbackHub", "Get Help": "Microsoft.GetHelp", "Tips": "Microsoft.Getstarted",
    "Maps": "Microsoft.WindowsMaps", "Microsoft 365": "Microsoft.MicrosoftOfficeHub",
    "Mixed Reality Portal": "Microsoft.MixedReality.Portal", "Movies & TV": "Microsoft.ZuneVideo",
    "Outlook": "Microsoft.OutlookForWindows", "People": "Microsoft.People", "Phone Link": "Microsoft.YourPhone",
    "Power Automate": "Microsoft.PowerAutomateDesktop", "Quick Assist": "MicrosoftCorporationII.QuickAssist",
    "Solitaire": "Microsoft.MicrosoftSolitaireCollection", "Teams": "MSTeams", "To Do": "Microsoft.Todos",
}


def _app(title: str, name: str, risk: str) -> Action:
    slug = re.sub(r"[^a-z0-9]+", "_", title.lower()).strip("_")
    return act(f"app.{slug}", f"Remove app: {title}", "Removes the app for the current user only.",
               "Frees space and removes its background activity.", risk, "Apps",
               lambda system: [RemoveAppStep(name)], admin=False, **OPTIONAL)


APP_ACTIONS = [
    *(_app(title, name, "You can install it again from Microsoft Store. App data on this computer is deleted.")
      for title, name in APPS.items()),
    _app("Xbox Game Bar", "Microsoft.XboxGamingOverlay",
         "Ryzen X3D processors with two chiplets need Game Bar to choose the right cores. Keep it on those."),
    act("app.game_bar_links", "Stop Game Bar link prompts",
        "Prevents the app search window that some games open after Game Bar is removed.",
        "No prompt when a game starts.", "Select this only if you removed Game Bar.", "Apps",
        reg(*[(HKCU, rf"Software\Classes\{link}{path}", name, value) for link in ("ms-gamebar", "ms-gamingoverlay")
              for path, name, value in (("", "", f"URL:{link}"), ("", "URL Protocol", ""), ("", "NoOpenWith", ""),
                                        (r"\shell\open\command", "", r"C:\Windows\System32\systray.exe"))]),
        admin=False, **OPTIONAL),
]

RISKY_ACTIONS = [
    act("risky.memory_integrity_off", "Turn off Memory Integrity",
        "Turns off hypervisor-protected code integrity (HVCI).",
        "Microsoft names this as an option for more game performance. The gain varies by processor and game.",
        WEAKER + "Harmful drivers are blocked less well, and some anti-cheat systems refuse to start.", "Security",
        reg((HKLM, CONTROL + r"\DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity", "Enabled", 0)),
        restart="restart", conflicts=("security.memory_integrity",), **RISKY),
    act("risky.mitigations_off", "Turn off system-wide exploit mitigations",
        "Turns off kernel options such as Control Flow Guard for all programs.",
        "Older processors may gain a little speed. No reliable measurement was found.",
        WEAKER + "Attacks on browsers and games become easier. Some anti-cheat systems refuse to start.", "Security",
        reg((HKLM, CONTROL + r"\Session Manager\kernel", "MitigationOptions",
             "222222000002000000020000000000000000000000000000", "REG_BINARY")), restart="restart", **RISKY),
    act("risky.lsa_off", "Turn off LSA protection", "Removes the extra protection of the process that holds passwords.",
        NO_FPS, WEAKER + "Malware can read sign-in data more easily. A firmware lock may keep it on.", "Security",
        reg((HKLM, CONTROL + r"\Lsa", "RunAsPPL", 0)), restart="restart", **RISKY),
    act("risky.driver_blocklist_off", "Turn off the vulnerable driver blocklist",
        "Lets Windows load drivers that Microsoft blocks as exploitable.",
        "Only useful for an old tool that needs a blocked driver. " + NO_FPS,
        WEAKER + "Attackers use exactly these drivers.", "Security",
        reg((HKLM, CONTROL + r"\CI\Config", "VulnerableDriverBlocklistEnable", 0)), restart="restart", **RISKY),
    act("risky.smartscreen_off", "Turn off SmartScreen",
        "Turns off the check of downloaded programs and of web pages in Edge.",
        "No warning when unknown programs start. " + NO_FPS,
        WEAKER + "Harmful downloads start without a warning.", "Security",
        reg((HKLM, POLICIES + r"\Windows\System", "EnableSmartScreen", 0),
            (HKLM, POLICIES + r"\Edge", "SmartScreenEnabled", 0),
            (HKCU, r"Software\Microsoft\Windows\CurrentVersion\AppHost", "EnableWebContentEvaluation", 0)), **RISKY),
    act("risky.defender_cloud_off", "Turn off Defender cloud protection",
        "Stops cloud checks and the sending of sample files. Real-time protection stays on.",
        "No file samples leave the computer. " + NO_FPS,
        WEAKER + "New threats are found later. Tamper Protection may refuse this change.", "Security",
        lambda system: [DefenderStep("MAPSReporting", 0), DefenderStep("SubmitSamplesConsent", 2)], **RISKY),
    act("risky.defender_pua_off", "Allow potentially unwanted apps",
        "Defender no longer blocks adware and similar programs. Real-time protection stays on.",
        "Avoids false alarms for some tools. " + NO_FPS,
        WEAKER + "Adware can be installed without a warning. Tamper Protection may refuse this change.", "Security",
        lambda system: [DefenderStep("PUAProtection", 0)], **RISKY),
    act("risky.defender_tasks_off", "Turn off scheduled Defender scans",
        "Turns off Defender's scheduled scan and maintenance tasks. Real-time protection stays on.",
        "No scan starts while you play.",
        WEAKER + "Files that are never opened are no longer scanned. Start scans yourself.", "Security",
        _defender_tasks, **RISKY),
    act("risky.defender_notices_off", "Turn off Defender notices that need no action",
        "Hides summaries and recommendations by policy. Critical alerts stay on.", LESS_NOISE,
        WEAKER + "You may miss useful recommendations.", "Security",
        reg((HKLM, POLICIES + r"\Windows Defender Security Center\Notifications", "DisableEnhancedNotifications", 1)),
        **RISKY),
    act("risky.realtime_off", "Turn off Defender real-time protection",
        "Defender no longer checks files when they are opened.",
        "Can shorten loading times when many files are read. Windows may turn it on again by itself.",
        WEAKER + "Viruses run without being checked. Tamper Protection refuses this change until you turn it off in "
        "Windows Security yourself.", "Security",
        lambda system: [DefenderStep("DisableRealtimeMonitoring", 1)], **RISKY),
    act("risky.firewall_off", "Turn off Windows Firewall",
        "Turns off the firewall for domain, private and public networks.",
        "Only useful to find out whether the firewall blocks a game. " + NO_FPS,
        WEAKER + "Other devices on the network can reach open services. Turn it on again after the test.", "Security",
        lambda system: [FirewallStep(name) for name in ("Domain", "Private", "Public")], **RISKY),
    act("risky.updates_manual", "Install Windows updates only by hand",
        "Turns off automatic updates by policy. You can still check for updates in Windows Settings.",
        "No update download or restart while you play.",
        WEAKER + "Security holes stay open until you install updates yourself.", "Security",
        reg((HKLM, POLICIES + r"\Windows\WindowsUpdate\AU", "NoAutoUpdate", 1)), **RISKY),
    act("risky.uac_off", "Turn off User Account Control",
        "Programs get administrator rights without asking.", "No permission prompts. " + NO_FPS,
        WEAKER + "Malware gets full access at once. Some Store apps may not start.", "Security",
        reg((HKLM, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System", "EnableLUA", 0)),
        restart="restart", **RISKY),
    act("risky.cpu_mitigations_off", "Turn off Spectre and Meltdown protection",
        "Turns off Windows' protection against data leaks through the processor.",
        "Older processors may gain speed. Newer ones gain little or nothing.",
        WEAKER + "Programs and web pages may read data of other programs.", "Security",
        reg(*[(HKLM, CONTROL + r"\Session Manager\Memory Management", name, 3)
              for name in ("FeatureSettingsOverride", "FeatureSettingsOverrideMask")]), restart="restart", **RISKY),
    act("risky.dep_off", "Turn off Data Execution Prevention",
        "Changes the Windows boot option nx to AlwaysOff.",
        "Only useful for very old programs that crash with it. " + NO_FPS,
        WEAKER + "Many anti-cheat systems refuse to start. With BitLocker, Windows may ask for the recovery key at "
        "the next start.", "Security", lambda system: [BootNxStep()], restart="restart", **RISKY),
    act("risky.ipv4_only", "Use only IPv4 on all adapters",
        "Turns off IPv6, file and printer sharing, QoS and discovery on every adapter.",
        "No lower ping was shown. It can work around a faulty IPv6 connection.",
        "Microsoft advises against this. Shared folders and printers stop working. Prefer IPv4 is the safer choice.",
        "Network", _ipv4_only, **RISKY),
    act("risky.all_apps", "Remove all preinstalled Store apps on the list",
        "Removes every app under Apps and also Media Player, Camera, Clock, Sound Recorder and similar apps for this "
        "user. Microsoft Store, Snipping Tool, Notepad, Calculator, Photos and Paint stay.",
        "Frees space and removes background activity.",
        "App data is deleted. You must install each app again from Microsoft Store.", "Apps",
        _all_apps, admin=False, **RISKY),
    act("risky.edge_remove", "Uninstall Microsoft Edge",
        "Runs Edge's own uninstaller. WebView2 is a separate choice.",
        "Frees space. " + NO_FPS,
        "Links from Windows may stop working, and Windows Update can bring Edge back. "
        "Outside the European Economic Area Windows usually refuses.", "Apps",
        lambda system: [RemoveEdgeStep("edge")], **RISKY),
    act("risky.webview_remove", "Uninstall Microsoft Edge WebView2",
        "Removes the component that many apps use to show web content.",
        "Frees space. " + NO_FPS,
        "Apps such as Teams, Outlook, Widgets and some game launchers may stop opening. To bring it back, install the "
        "WebView2 Runtime from Microsoft again.", "Apps", lambda system: [RemoveEdgeStep("webview")], **RISKY),
]

ACTIONS = [*RECOMMENDED, *EXTRA, *APP_ACTIONS, *RISKY_ACTIONS]
