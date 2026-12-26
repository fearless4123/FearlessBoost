# Settings research

What each reviewed setting does, where it comes from, how strong the evidence is, and what was left out. Research date: December 2026.

## Summary

- Most "debloat" settings reduce noise, background work or data sharing. **They do not raise the frame rate measurably**, and the app says so.
- No Windows setting shortens the route to a game server. Settings can remove local delays, usually well below a millisecond. The delay that people notice comes from Wi-Fi and from full router queues.
- Some popular tweaks have no effect or are counterproductive. They are listed under [Left out](#left-out).
- No setting here was benchmarked for this document. Compare your own runs in Performance Lab.

## Evidence levels

| Level | Meaning |
|---|---|
| **A** | The vendor documents the setting or value |
| **B** | Independent people publish measurements or a reproducible method |
| **C** | Community knowledge only. The target is known, the benefit is not proven |

The level describes how well the *setting* is documented. It does not promise a benefit.

## Recommended

"Select recommended" picks these. All can be undone from History.

| Action | Target | Evidence | Notes |
|---|---|---|---|
| `windows.game_mode` | `GameBar\AutoGameModeEnabled=1` | A [1] | On by default in current Windows |
| `power.gaming_plan` | Copy of Ultimate Performance; USB suspend and PCIe ASPM off on AC | B [2] | More power and heat. Existing plans are never edited. Active Ultimate Performance or Bitsum Highest Performance counts as done |
| `windows.background_apps` | `AppPrivacy\LetAppsRunInBackground=2` | A [3] | Store apps lose background notifications |
| `windows.widgets` | `Dsh\AllowNewsAndInterests=0` | A [4] | Windows 11 |
| `windows.copilot` | `WindowsCopilot\TurnOffWindowsCopilot=1` | A [5] | Deprecated policy; the Copilot app is a separate package |
| `windows.edge_background` | Edge `StartupBoostEnabled=0`, `BackgroundModeEnabled=0` | A [6] | |
| `windows.pointer_precision` | `Mouse\MouseSpeed`, `MouseThreshold1/2 = 0` | C [2] | No effect in games that read raw input |
| `windows.visual_effects` | Animations and transparency off | C [2] | Comfort only |
| `windows.context_menu` | Empty per-user COM override | C [2] | Comfort only. Undocumented, so an update may end it |
| `network.adapter_power` | `*EEE`, `WakeOnLink`, `PnPCapabilities=24` and similar | B [2][7] | Physical adapters and existing driver options only |
| `network.delivery_optimization` | `DODownloadMode=0` | A [8] | Updates still arrive from Microsoft |
| `privacy.suggestions` | `ContentDeliveryManager`, Start and Explorer suggestions | C [2][9] | |
| `privacy.personalisation` | Advertising ID, tailored experiences, feedback prompts | A [3] | |
| `privacy.diagnostics` | `AllowTelemetry=1` | A [10] | `0` is honoured only on Enterprise and Education, so an existing `0` is kept and not proposed |

## Optional

| Action | Target | Evidence | Notes |
|---|---|---|---|
| `power.high_performance` | Built-in High performance plan | A | Contradicts `power.gaming_plan`; pick one |
| `power.devices` | USB and HID suspend and wake values | C [2] | Existing values only |
| `graphics.msi_mode` | `MSISupported=1` for display adapters | A for the value, C for the benefit [12] | Microsoft leaves this choice to the driver package |
| `graphics.nvidia_p0` | `DisableDynamicPstate=1` | C [2] | No NVIDIA documentation and no controlled FPS test found |
| `graphics.visual_c` | Visual C++ 2005 to 2022 | A [13] | Compatibility only. Installed through winget, which checks file hashes |
| `games.timer_requests` | `GlobalTimerResolutionRequests=1` | B [7][14] | See [Timer resolution](#timer-resolution-and-islc) |
| `games.scheduler_reserve` | `SystemResponsiveness=10` | A [15] | Values below 10 are treated as 20, so the popular `0` does nothing |
| `games.cs2_priority` | `PerfOptions\CpuPriorityClass=3` for cs2.exe | C | See [Process Lasso](#process-lasso-and-counter-strike-2) |
| `games.process_lasso` | winget `BitSum.ProcessLasso` | A for the program | Another company's program; starts with Windows |
| `games.process_lasso_cs2` | `cs2.exe` rules in `prolasso.ini` | A for the format, C for the benefit [24] | See [Process Lasso](#process-lasso-and-counter-strike-2). Contradicts `games.cs2_priority` |
| `games.capture` | Game DVR and controller shortcut | C [2] | Helps only if background recording was on |
| `games.mouse_throttle` | `RawMouseThrottleEnabled=0` | C [2] | Windows 11. Background windows only |
| `games.accessibility_keys` | Shortcut bit of Sticky, Toggle and Filter Keys | A [16] | Features stay available |
| `network.prefer_ipv4` | `DisabledComponents=0x20` | A [17] | Microsoft's alternative to turning IPv6 off |
| `network.tcp_acknowledge` | `TcpAckFrequency=1`, `TCPNoDelay=1` | C | TCP only. Most shooters use UDP |
| `windows.theme_black` | Theme and accent values | C [2] | Comfort only |
| `windows.background_black` | Empty wallpaper, black background | C [2] | Comfort only |
| `windows.sign_in_plain` | Two documented logon policies | A | Comfort only |
| `windows.file_extensions` | `HideFileExt=0` | C | Safety benefit |
| `windows.store_updates` | `WindowsStore\AutoDownload=2` | A | App security fixes wait until you update |
| `windows.search_web` | `DisableSearchBoxSuggestions=1` | A | |
| `windows.remote_assistance` | `fAllowToGetHelp=0` | A | |
| `security.memory_integrity` | `HypervisorEnforcedCodeIntegrity\Enabled=1` | A [11] | **Security, not speed.** Microsoft lists turning it *off* as a gaming option [1] |
| `privacy.recall` | `WindowsAI\DisableAIDataAnalysis=1` | A [5] | Copilot+ PCs |

`app.*` entries remove one named Store app for the current user. They cannot be undone automatically. Keep Xbox Game Bar on Ryzen X3D processors with two chiplets: AMD's driver uses it to recognise games.

## Separate consent

These lower protection or remove a lot. The user decides; the app shows the risk and recommends none of them. They are never part of a set. Each needs its own review, its own consent tick and its own approval.

| Action | Effect | Notes |
|---|---|---|
| `risky.memory_integrity_off` | HVCI off | Documented by Microsoft for gaming [1]. Some anti-cheat systems require it on |
| `risky.mitigations_off` | Kernel mitigation options off | No reliable benefit found |
| `risky.lsa_off` | LSA protection off [18] | No performance benefit. A UEFI lock can keep it on |
| `risky.driver_blocklist_off` | Vulnerable driver blocklist off [19] | No performance benefit |
| `risky.smartscreen_off` | SmartScreen off for apps and Edge | No performance benefit |
| `risky.defender_cloud_off` | MAPS and sample submission off [20] | Real-time protection stays on |
| `risky.defender_pua_off` | Blocking of unwanted apps off [20] | |
| `risky.defender_tasks_off` | Scheduled scan and maintenance off | |
| `risky.defender_notices_off` | Non-critical notices hidden | |
| `risky.ipv4_only` | IPv6, file sharing, QoS and discovery unbound | Microsoft advises against it [17] |
| `risky.all_apps` | Removes a fixed list of preinstalled apps | Cannot be undone |
| `risky.edge_remove` | Edge's own uninstaller | Windows usually refuses outside the EEA. WebView2 is a separate choice |
| `risky.webview_remove` | WebView2's own uninstaller | Apps that show web content through it may stop opening. Cannot be undone from History |
| `risky.realtime_off` | Defender real-time protection off [20] | Windows refuses while Tamper Protection is on, and may turn protection on again by itself |
| `risky.firewall_off` | Firewall off for all three profiles | No performance benefit. Useful only as a short test |
| `risky.updates_manual` | `WindowsUpdate\AU\NoAutoUpdate=1` | Manual checks still work. Security fixes wait for the user |
| `risky.uac_off` | `EnableLUA=0` | No performance benefit. Some Store apps may not start |
| `risky.cpu_mitigations_off` | `FeatureSettingsOverride=3`, `FeatureSettingsOverrideMask=3` | Spectre and Meltdown protection off. Gain depends on the processor; little or none on current ones |
| `risky.dep_off` | Boot option `nx AlwaysOff` | No performance benefit. Anti-cheat may refuse to start; BitLocker may ask for the recovery key |

Tamper Protection and the security services themselves are not reachable by any action, and the recommended and optional tiers cannot lower any protection. Tests enforce both. If Tamper Protection refuses a Defender change, the app reports the failure and stops. It never works around it; a guide shows where the user can turn it off.

## Guides

### Timer resolution and ISLC

- Since Windows 10 version 2004, a timer request affects only the process that makes it. In Windows 11, a minimised or covered window can lose its higher resolution [14].
- ISLC's custom timer therefore does not reach a game on Windows 11 unless `games.timer_requests` is on.
- 0.5000 ms is not always best. PC-Tuning describes a benchmark that sometimes finds values slightly above 0.5 steadier [7]. Many games already request 1 ms or less.
- The suggested list limits are 6, 12 and 24 GB for 16, 32 and 64 GB of memory (× 1024 in ISLC). These are community values. The author's default is 1024 MB for both limits. No authoritative source for the larger values was found.

### Process Lasso and Counter-Strike 2

- `games.process_lasso` installs the program through winget. `games.process_lasso_cs2` writes the rules for `cs2.exe` to its configuration file, in the format that Bitsum documents [24]. Rules for other programs stay byte for byte the same.
- Values: high CPU priority, thread boosts on, affinity without CPU 0, high I/O priority, normal GPU and memory priority, efficiency mode off, Bitsum Highest Performance for the game and at start.
- The affinity rule is set only with 8 to 64 logical processors. With fewer, giving one up costs too much.
- The Process Lasso window must be closed, because it can overwrite the file. The app refuses to write while it is open. Bitsum says that its background service reloads the file by itself.
- Bitsum's own documentation prefers lowering background programs over raising important ones. I/O priority is only a hint, and anti-cheat can block some values.
- No controlled measurement for leaving out CPU 0 was found. Press reports quote a Valve engineer who advised against such tools in Counter-Strike 2; the original statement could not be opened, so this is unverified and the app does not repeat it.

### Delay under load

Queue management in the router (fq_codel, CAKE) is the effective fix for ping that rises during downloads [21][22]. The app's Network Check can measure before and after.

## Left out

| Item | Reason |
|---|---|
| `NetworkThrottlingIndex=0xFFFFFFFF` | A published measurement shows *higher* network DPC latency with it [23] |
| `SystemResponsiveness=0` | Windows treats it as 20 [15] |
| `Win32PrioritySeparation=0x26` | Same behaviour as the client default |
| TrustedInstaller takeover and safe-mode scripts that change Defender | Bypasses Tamper Protection. The setting must then stay as it is |
| Removing Windows features and capabilities in bulk | Hard to restore |
| Installing DirectX 9 files through winget | The package reported success on the test machine but installed no files. Replaced by a guide |
| "Everything from Microsoft" app removal | Would also match the Linux subsystem with its files, runtimes and developer tools. A fixed list is used instead |
| Forced NVMe driver | Unsupported, and reported to break DirectStorage |
| Write-cache buffer flushing off | Data loss on power failure |
| Cleanup of `C:\XboxGames`, `inetpub` and similar folders | Deletes games or system files |
| BitLocker off, activation and product keys | Outside the purpose of the app |
| Editing Store and Notepad `settings.dat` | Private format. Replaced by a guide |
| Replacing account picture files | Changes system files. Replaced by a guide |
| Error reporting, automatic maintenance, SafeSearch, passkeys, cursors, sounds off | No benefit for games, unwanted side effects |
| Multiplane overlay off | A workaround for flicker with some drivers, not a general improvement |
| Memory compression off | Can cause stutter when memory runs low |

## Method

The scripts in FR33THY's Ultimate repository were read at commit `a0a33a57`, not run. Their targets were compared with Microsoft documentation and with the projects below. Scripts were not copied; the app sets the documented values itself and records the previous ones. Projects under GPL or AGPL were used for reading only.

Checked on disposable GitHub Actions machines (Windows Server 2022 and 2025): every applicable action is applied, verified and undone. Actions whose hardware, app or default value was missing there ran only against the simulated Windows: `graphics.msi_mode`, `graphics.nvidia_p0`, `power.devices`, `privacy.diagnostics`, `games.timer_requests`, `risky.defender_cloud_off`, `risky.defender_pua_off`, `risky.realtime_off`, `risky.all_apps`, the processor rule of `games.process_lasso_cs2` and most `app.*` entries. The restore point option was not exercised on real Windows either.

**Not checked:** physical Windows 10 and 11 PCs, laptops, AMD and Intel graphics, and any effect on frame rate or ping.

## Sources

1. Microsoft Support, [Options to optimize gaming performance in Windows 11](https://support.microsoft.com/en-us/windows/options-to-optimize-gaming-performance-in-windows-11-a255f612-2949-4373-a566-ff6f3f474613). The page body did not load in our tools; its content is known from search excerpts.
2. FR33THY, [Ultimate](https://github.com/FR33THYFR33THY/Ultimate), MIT
3. Microsoft, [Policy CSP: Privacy](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-privacy)
4. Microsoft, [Policy CSP: NewsAndInterests](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-newsandinterests)
5. Microsoft, [Policy CSP: WindowsAI](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-windowsai)
6. Microsoft, [Edge policies](https://learn.microsoft.com/en-us/deployedge/microsoft-edge-policies)
7. valleyofdoom, [PC-Tuning](https://github.com/valleyofdoom/PC-Tuning) and [TimerResolution](https://github.com/valleyofdoom/TimerResolution), GPL-3.0
8. Microsoft, [Delivery Optimization reference](https://learn.microsoft.com/en-us/windows/deployment/do/waas-delivery-optimization-reference)
9. Raphire, [Win11Debloat](https://github.com/Raphire/Win11Debloat), MIT; Chris Titus Tech, [winutil](https://github.com/ChrisTitusTech/winutil), MIT
10. Microsoft, [Policy CSP: System](https://learn.microsoft.com/en-us/windows/client-management/mdm/policy-csp-system)
11. Microsoft, [Enable memory integrity](https://learn.microsoft.com/en-us/windows/security/hardware-security/enable-virtualization-based-protection-of-code-integrity)
12. Microsoft, [Enabling message-signaled interrupts in the registry](https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/enabling-message-signaled-interrupts-in-the-registry)
13. Microsoft, [Latest supported Visual C++ redistributables](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist)
14. Microsoft, [timeBeginPeriod](https://learn.microsoft.com/en-us/windows/win32/api/timeapi/nf-timeapi-timebeginperiod)
15. Microsoft, [Multimedia Class Scheduler Service](https://learn.microsoft.com/en-us/windows/win32/procthread/multimedia-class-scheduler-service)
16. Microsoft, [STICKYKEYS structure](https://learn.microsoft.com/en-us/windows/win32/api/winuser/ns-winuser-stickykeys)
17. Microsoft, [Configure IPv6 in Windows](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-ipv6-in-windows)
18. Microsoft, [Additional LSA protection](https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/configuring-additional-lsa-protection)
19. Microsoft, [Recommended driver block rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/microsoft-recommended-driver-block-rules)
20. Microsoft, [Set-MpPreference](https://learn.microsoft.com/en-us/powershell/module/defender/set-mppreference) and [Tamper Protection](https://learn.microsoft.com/en-us/defender-endpoint/prevent-changes-to-security-settings-with-tamper-protection)
21. OpenWrt, [SQM](https://openwrt.org/docs/guide-user/network/traffic-shaping/sqm)
22. IETF, [RFC 8290, FQ-CoDel](https://www.rfc-editor.org/rfc/rfc8290)
23. djdallmann, [GamingPCSetup](https://github.com/djdallmann/GamingPCSetup), MIT
24. Bitsum, [INI configuration file](https://bitsum.com/apps/process-lasso/docs/reference/ini-config/)

Rows without a number rest on general Windows knowledge and were not checked against a source for this document.
