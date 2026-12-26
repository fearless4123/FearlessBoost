"""Manual steps with values calculated for this computer. Sources: docs/SETTINGS_RESEARCH.md."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Guide:
    title: str
    about: str
    steps: tuple[str, ...]
    caution: str = ""
    link_label: str = ""
    link: str = ""
    values: dict = field(default_factory=dict)


def standby_limit_mb(memory_bytes: int) -> int:
    """The suggested ISLC limit: 6 GB of 16, 12 of 32, 24 of 64. ISLC expects whole gigabytes times 1024."""
    installed = round(memory_bytes / 2**30 / 4) * 4 or 4  # Windows reports a little less than is installed
    return max(1, round(installed * 0.375)) * 1024


def build(memory_bytes: int) -> list[Guide]:
    return [
        Guide("ISLC (Intelligent Standby List Cleaner)",
              "Empties the standby memory list when free memory runs low. Useful only if games stutter while "
              "memory is almost full.",
              ("Download ISLC from its author, Wagnardsoft.",
               "Set 'The list size is at least' to {limit} MB.",
               "Set 'Free memory is lower than' to {limit} MB.",
               "Turn on 'Enable custom timer resolution' and enter 0.5000 as the wanted resolution. On some "
               "computers a value near 0.5060 is steadier, so measure both.",
               "Turn on 'Start ISLC minimized and auto-Start monitoring' and 'Launch ISLC on user logon'.",
               "Press Start."),
              "On Windows 11 the timer value reaches games only after 'Let timer requests apply system-wide' is on. "
              "The memory limits are community values; the author's default of 1024 MB empties the list less often.",
              "Open the ISLC page", "https://www.wagnardsoft.com/", {"limit": str(standby_limit_mb(memory_bytes))}),
        Guide("Process Lasso for Counter-Strike 2",
              "FearlessBoost can install Process Lasso and set these rules: see Games under Reviewed settings. "
              "To set them by hand, start the game, right-click cs2.exe and choose:",
              ("Options > Power: choose Bitsum Highest Performance as the active power profile.",
               "CPU Priority: Always > High.",
               "Windows Dynamic Thread Priority Boosts: on.",
               "CPU Affinity: Always > everything except CPU 0.",
               "I/O Priority: Always > High.",
               "GPU Priority: Always > Normal.",
               "Memory Priority: Always > Normal.",
               "Efficiency Mode: Always > Off.",
               "Performance profile (boost): Always > On.",
               "Power Profile: Always > Bitsum Highest Performance."),
              "Keep all processors for the game if yours has fewer than 8 logical processors.",
              "Open the Process Lasso page", "https://bitsum.com/"),
        Guide("Tamper Protection",
              "Windows protects Defender settings from other programs. FearlessBoost does not bypass this. Only you "
              "can turn it off.",
              ("Open Windows Security > Virus & threat protection > Manage settings.",
               "Turn off Tamper Protection, then make the Defender change under Separate consent.",
               "Turn Tamper Protection on again afterwards."),
              "While it is off, malware can change Defender settings too.",
              "Open Windows Security", "windowsdefender://threatsettings"),
        Guide("Graphics settings in Windows",
              "Windows sets these values together with the graphics driver.",
              ("Turn on 'Optimizations for windowed games' for DirectX 10 and 11 games.",
               "Test 'Hardware-accelerated GPU scheduling' on and off. Frame generation needs it on.",
               "Turn on variable refresh rate if your monitor supports it."),
              "", "Open graphics settings", "ms-settings:display-advancedgraphics"),
        Guide("DirectX 9 files for older games", "Needed only if an older game reports a missing d3dx9 or xinput file.",
              ("Download the DirectX End-User Runtime Web Installer from Microsoft.",
               "Clear the Bing Bar option if it is offered, then finish the setup."),
              "", "Open the Microsoft download page", "https://www.microsoft.com/en-us/download/details.aspx?id=35"),
        Guide("Monitor refresh rate", "Windows sometimes keeps a new monitor at 60 Hz.",
              ("Open advanced display settings.", "Choose the highest refresh rate of your monitor."),
              "", "Open advanced display settings", "ms-settings:display-advanced"),
        Guide("Lower delay under load",
              "Delay that rises while someone downloads comes from full queues in the router. No Windows setting "
              "fixes this.",
              ("Use a cable for the test. Wi-Fi adds its own delay.",
               "Measure latency with Network Check, then again during a large download.",
               "If it rises a lot, turn on SQM (fq_codel or CAKE) in the router and set about 90% of your "
               "measured speed.",
               "Measure again. For games, test the address of the game server, not a speed test server."),
              "Changing the DNS server does not lower the ping in a game.",
              "Open the OpenWrt SQM guide", "https://openwrt.org/docs/guide-user/network/traffic-shaping/sqm"),
        Guide("Notepad, Store and account picture",
              "These settings are stored in private app files, so change them in the app itself.",
              ("Notepad > Settings: turn off session restore, spell check, autocorrect and Copilot as you like.",
               "Microsoft Store > profile picture > Settings: turn off video autoplay and personalised experiences.",
               "Windows Settings > Accounts > Your info: choose a plain black picture.",
               "Windows Settings > Personalisation > Lock screen: choose Picture and a plain black image."),
              "", "Open lock screen settings", "ms-settings:lockscreen"),
    ]
