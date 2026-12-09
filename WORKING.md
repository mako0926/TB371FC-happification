# WORKING — what is known to work on the TB371FC

Only items with ✅ **WORKING** or 🟡 **REPORTED** evidence, drawn from
`modules-and-fixes.md` and the catalog generally. Nothing unverified is
listed here. If an item is not on this page, treat it as unproven.

**Last verified: 2026-12-09**

**Our own builds** (Lineage Improved v1, direct 6.12 recovery image,
device-tree skeleton) are **not** listed here — they are audited/built
but not yet device-tested, so they do not meet the WORKING/REPORTED
bar. They live in [`ROADMAP.md`](ROADMAP.md).

**Status ladder (exact definitions):** ✅ **WORKING** — the author tested it
on their own TB371FC *and* at least one independent user confirmed the same
result, or the repo's own docs record a device test. 🟡 **REPORTED** — one
or more forum users say it works; not independently confirmed.

**Dating rule:** every entry gives the post date, the date read
(Dec 5–6, 2026), and the version date where known.

---

## ✅ WORKING

| Item | What works | Source | Post date | Date read | Status |
|---|---|---|---|---|---|
| TFA 4-speaker fix (`TB371FC_TFA_Profile_Fix.zip`, 9.84 KB) | All 4 speakers work fully on GSI and ZuxOS after adding TFA Profile `voice_nonRotation` to `/vendor/etc/mixer_paths_qrd.xml` | qianxu (4PDA st=1740, #1755); confirmed by Dimonneori | Jul–Sep 2026 | Dec 6, 2026 | ✅ WORKING |
| ZUI 15.0.440 rescue firmware (`TB371FC-ZUI_15.0.440_FASTBOOT_QFIL_v2.zip`) | Proven brick-recovery base; installed repeatedly via QFIL + testpoint after bricking. Rescue only — not a daily-driver ROM. | papa.top, 4PDA post #1591 | Mar 3, 2026 | Dec 6, 2026 | ✅ WORKING |
| Desktop Linux 6.12, R191/R226 ([oproskyrin/TB371FC-6.12](https://github.com/oproskyrin/TB371FC-6.12)) | Author device-tested: KDE Plasma 6, touch, Wi-Fi, Bluetooth, 4 speakers, backlight, battery gauge, Adreno 650 freedreno OpenGL 4.6, Chromium GPU, USB3 peripheral. Dev paused 2026-11-05. Not a daily driver: no cameras, no suspend, 60 Hz, no HW video decode, pen unconfirmed. | Repo docs + `ANALYSIS.md` | R226 tested 2026-11-01 | Dec 6, 2026 | ✅ WORKING |

## 🟡 REPORTED

| Item | What works | Source | Post date | Date read | Status |
|---|---|---|---|---|---|
| `/proc/support_pen` command | `echo '1,1' > /proc/support_pen` as root enables Precision Pen 2/3 on GSI **in DSU mode only** and on stock after Magisk root (resets after reboot) | perillamint / Leo (XDA pp.33, 62–63); Bunnies (4PDA st=1440) | May–Oct 2025 | Dec 6, 2026 | 🟡 REPORTED |
| polipan's stylus Magisk module (`magisk-tb371fc-stylus.zip`, 3.4 KB) | Stylus works perfectly on ZUI 16.0.474 and Evolution X 10.7 GSI via DSU; persists | polipan (XDA p.70) | May–Sep 2026 | Dec 6, 2026 | 🟡 REPORTED |
| AP500U vendor fix (`vendor.img` + `odm.img`) | AP500U stylus connection fixed on the ZUI 17 port; flash in FastbootD; [wdfiles.ru/Oye2](https://wdfiles.ru/Oye2) (200, Dec 6, 2026) | Bunnies (4PDA st=1400) | Oct–Nov 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Bunnies `TB371FC-Fix.zip` v1/v2 | Main typing keys work; v2 adds volume/power-off keys and working touchpad settings menu. Limits: function keys and APP1/APP2 keys still dead; camera Photo/Documents modes blue tint after v1 | Bunnies (4PDA st=1440); tester iSailren | Oct 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Adreno video driver `A65X-819.2.zip` (v819.2, May 25, 2025) | ≤2% gain in 3DMark; OEM camera/UI fine; tablet faster than on ZUI 15 | ＶL A D (4PDA st=1620) | Mar 2026 | Dec 6, 2026 | 🟡 REPORTED |
| SetEdit / CtsPreconditions language method | System language change on CN ROMs, works even locked; Spanish 95% on 474; German on locked 575 | XDA (Ledesma90, Saumer, Gelee111) | 2024 | Dec 6, 2026 | 🟡 REPORTED |
| `ZUI_RUSSIAN_NOGAPPS.zip` (133.92 MB) | APatch russification installed without GApps — all normal; [4PDA download](https://4pda.to/forum/dl/post/31075881/ZUI_RUSSIAN_NOGAPPS.zip) (403 via curl — bot-guard) | user95123 (4PDA st=160) | Jul 2024 | Dec 6, 2026 | 🟡 REPORTED |
| `RUSSIAN.ZIP` + video driver + anti-bootloop (APatch) | Russian language via APatch patches section; code `xiaoxin2023` if prompted; "1 button" mode in anti-bootloop | Bunnies / V L A D S. (4PDA st=160, st=360, st=820) | Jul–Oct 2024 | Dec 6, 2026 | 🟡 REPORTED |
| MoreLocale2 (`morelocale-2_4_5.apk`) | Locale change via ADB grant; keeps battery icon | nunits (XDA) | 2024 | Dec 6, 2026 | 🟡 REPORTED |
| Language Settings.apk | Language change without the zhzh method (which breaks Prime Video) | XDA | 2024 | Dec 6, 2026 | 🟡 REPORTED |
| LSEC russification | No-root russification for pseudo-globals | 4PDA st=940 | 2024 | Dec 6, 2026 | 🟡 REPORTED |
| ZuiTranslator V3.1.5 | ZUI 15/16 translation module; [repo](https://github.com/leyrshroud/ZuiTranslator) (200) · [V3.1.5](https://github.com/leyrshroud/ZuiTranslator/releases/tag/V3.1.5) (200) | leyrshroud; Mez12 (4PDA st=1240) | Jul 14, 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Korean debloat program (dwas_sns) | Windows program deletes China/Lenovo/ZUI/theme apps; fixes 575 Google Basic Services; skip Wi-Fi in setup | dwas_sns (4PDA) | May 2024 | Dec 6, 2026 | 🟡 REPORTED |
| Magisk patched boot (patch-your-own) | Root by patching the **original** boot on the tablet via Magisk/APatch; boot must match exact version + slot | papa.top / lukin5219 (4PDA st=1120, st=1140) | Feb 2025 | Dec 6, 2026 | 🟡 REPORTED |
| APatchLite_10765 | Modified APatch, no password; only build guaranteed for correct module operation with Infinity X 3.2 GSI | V L A D / NickWork (4PDA st=1240) | Jul 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Anti-bootloop module | Install before video-driver modules / Bunnies fix; disable via volume keys if it hangs | 4PDA | 2024–2025 | Dec 6, 2026 | 🟡 REPORTED |
| `liboemcrypto_DRM_Disabler_v1.5.zip` / `liboemcryptodisabler` | Makes video apps work at L3 (drops L1 → L3); Netflix workaround: open, wait for error, close, repeat 3× | hzy132 (4PDA) | Dec 2024 | Dec 6, 2026 | 🟡 REPORTED |
| `ZUI_MOD.zip` (1.26 MB) | Magisk module; Play Market works, no VPN needed to sign in; [4PDA download](https://4pda.to/forum/dl/post/32818030/ZUI_MOD.zip) (403 via curl — bot-guard) | Bunnies (4PDA st=1140, #1156) | Feb 25, 2025 | Dec 6, 2026 | 🟡 REPORTED |
| `magisk_474.img.txt` (96 MB) | Magisk-patched boot image for firmware 474; `fastboot flash boot magisk_474.img.txt` or via TWRP. Prefer patching your own boot. Link unreachable from this host (curl timeout Dec 6, 2026) — not confirmed dead. | Bunnies (4PDA st=1140, #1156) | Feb 25, 2025 | Dec 6, 2026 | 🟡 REPORTED |
| vaddy1 debloat (`touch_fix v5.2` + `zui_debloat v4.9.2`) | Debloat Chinese ZUI 16.0.474 ("fastest" per vaddy1); disables thermal throttling / animations / verification | vaddy1 (4PDA st=1680) | Oct 2024–Jun 2026 | Dec 6, 2026 | 🟡 REPORTED |
| ZUI16 ADB debloat recipe (~110 lines) | `adb shell pm uninstall --user 0 …`; install Google Play first | rayone (XDA p.49) | Oct 2024 | Dec 6, 2026 | 🟡 REPORTED |
| Hidden Dolby Atmos equalizer | Via `Activity_Launcher.zip`; native Dolby inactive on built-in speakers on 474 | XDA / 4PDA | 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Wi-Fi 5 GHz fix | Manually change router channel (Ch. 48 reported) | XDA p.32 | Jun 2024 | Dec 6, 2026 | 🟡 REPORTED |
| Lenovo One auto-Bluetooth | Disable in Settings > Freestyle on a neighbouring device | lddnsk | 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Smoothness tweaks | Forced GPU rendering + disable all animations + disable window-level blur in dev options | 4PDA st=1620 | 2025 | Dec 6, 2026 | 🟡 REPORTED |
| DSU dual-boot (AOSP 15/16) | Stock ZUI Developer options → DSU Sideloader downloads AOSP 15/16 with/without GApps; switch via notification shade. Cannot choose system at boot. | ShumAleks / changing (4PDA st=1120) | Feb 6, 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Stock update path 430 → 474 | Re-flash 430 via OTA.zip first, then 474 installs cleanly | glazunoff (4PDA st=1120, #1122) | Jan 22, 2025 | Dec 6, 2026 | 🟡 REPORTED |
| "First custom" (stock 15.0.664 + APatch) | Stock 664 + APatch root, no Chinese apps, with localisation; flashes both A/B slots; install via `Flashall.bat`, APatch code `xiaoxin2023`; no OTA. Conflict: two users report no APatch/no Russian after flashing, author insists it is present but hidden — unresolved (4PDA st=80) | dsafrrot (4PDA st=60, st=80) | Jun–Jul 2024 | Dec 6, 2026 | 🟡 REPORTED |
| kotC9 custom kernel (`kotC9/tb371fc_kernel`) | Earliest custom-kernel source in the topic; Q706F sources rebuilt with TB371FC config; boots 664 Android — display, charging, adb, buttons work; touchscreen initially not, display stops redrawing, SELinux AVC denials; "far from final" | kotC9 (4PDA st=200, #202, #206) | Jul 2024 | Dec 6, 2026 | 🟡 REPORTED |
| TWRP 3.7.1 install | `fastboot flash boot twrp.img` then `fastboot reboot recovery`; landscape-only, minor layout glitch | XDA p.50 | Oct–Nov 2024 | Dec 6, 2026 | 🟡 REPORTED |
| QFIL / EDL recovery procedure | QFIL 2.0.3.5 Flat Build, disable driver signature enforcement, install Qualcomm driver, connect tablet last; driver zip in post (18.35 MB) | papa.top, 4PDA post #744 | Oct 14, 2024 (edited Mar 3, 2026) | Dec 6, 2026 | 🟡 REPORTED |
| Stock ZUI 16.0.474 daily driver (unlocked, rooted/debloated) | Latest stock, smooth; L3 after unlock; touchscreen freezes reported | Multiple (XDA, 4PDA) | 2024–2026 | Dec 6, 2026 | 🟡 REPORTED |
| Global firmware 1.5.3 (papa.top) | 4 speakers work on global firmware, per papa.top — speakers on ports generally are disputed, see `global-ports.md` §1 | papa.top (4PDA st=1120, #1130) | Feb 4, 2025 | Dec 6, 2026 | 🟡 REPORTED |
| Treble GSI in DSU (Evolution X, LineageOS, crDroid, Infinity X, E/OS) | Boots and runs, mostly in DSU; 2 speakers by default (TFA fix exists); pen only via DSU-only command; camera unresolved; some bank apps refuse | Multiple (XDA, 4PDA) | 2024–2026 | Dec 6, 2026 | 🟡 REPORTED |
| All refresh rates in DSU (60/120/144 Hz) | LineageOS 22.2 in DSU on Marko's tablet: **all three refresh rates work** — the vendor HWC reports every mode to the GSI, so a GSI only has to lift the framework cap. Keyboard and Wi-Fi also work in the same DSU. | Marko, Dec 7 DSU, confirmed Dec 9, 2026 | Dec 7, 2026 | Dec 9, 2026 | 🟡 REPORTED |
| 17 partition backups (Dec 7, 2026) | boot_a, dtbo_a, recovery_a, persist, vbmeta, modem and 11 more partitions dumped and hash-verified; on Drive as `backup.zip` (44,419,345 bytes). No full EDL readback and no `super` / `system` / `vendor` backup yet. | Marko/Muse, Dec 7, 2026 | Dec 7, 2026 | Dec 9, 2026 | 🟡 REPORTED |

---
*Excluded on purpose: ZUI 16.0.443 L1 fix (reports conflict, unresolved — ⚪ UNVERIFIED, see `stock-firmware.md` §2); PlayIntegrityFix v18.6 (link 404 — 🔴 DEAD),
Lenovo Software Fix PC app (reports device unsupported — 🔴 BROKEN),
`TB371FC-Stylus.zip` for ZUI 17 (untested — ⚪ UNVERIFIED), touch-freeze
workaround (disputed — ⚪ UNVERIFIED), battery-icon fix and AAC charge
limit (claim only — ⚪ UNVERIFIED), stylus-on-474 failure (reported
broken, unresolved). See `modules-and-fixes.md` for those.*
