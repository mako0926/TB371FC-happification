# Modules & fixes

Magisk / APatch modules, stylus and speaker fixes, video drivers, language
/ russification and debloat for the TB371FC. **Review any AI-assembled or
third-party script before running it.**

**Last verified: 2026-12-06**

**Status ladder (exact definitions):** ✅ **WORKING** — author tested it on
their own TB371FC *and* at least one independent user confirmed the same
result, or the repo's own docs record a device test. 🟡 **REPORTED** — one
or more forum users say it works; not independently confirmed. ⚪
**UNVERIFIED** — claimed with no test evidence, or reports conflict
unresolved. 🔴 **BROKEN / DEAD** — method fails, link dead (404), or work
abandoned with no working result.

**Link rules:** named Markdown links only, in tables. A 403 from 4PDA/XDA
via curl is the sites' bot-guard, **not** proof the link is dead — those
pages were read in a device browser on Dec 6, 2026. A 404 is DEAD.
Truncated links are marked TRUNCATED, never repaired. No binaries hosted.

---

## 1. TFA 4-speaker fix for GSI / customs — the key GSI fix

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| `TB371FC_TFA_Profile_Fix.zip` (9.84 KB) | Magisk module; adds TFA Profile `voice_nonRotation` (~line 2760) to `/vendor/etc/mixer_paths_qrd.xml` → all 4 speakers on GSI/ZuxOS | Drive file ID `10YpLBx1AshM1YbFrv6VMNnKefPQI2KIS` — **no full URL in sources, do not guess it** | ✅ WORKING | Jul–Sep 2026 |

- **Source:** qianxu (4PDA st=1740, #1755); confirmed by Dimonneori.
- **Background:** before this fix (Oct 2025) there was NO working GSI
  speaker fix. It resolves the Feb 2025 dispute (papa.top: 4 speakers on
  global 1.5.3 vs "in all GSIs only 2 speakers") — both were true then.
- **Deeper root cause (4PDA st=1340, #1342–1361, and st=1360, #1362–
  1381, Oct 2025 — PointStable, Bunnies, Lycurgus):** rotation handling
  is ZUI's custom AudioService in `services.jar` (message 48,
  `gsensor_rotation=<value>`) + the `audio.primary.kona.so` HAL + the
  Dolby stack — NOT Dolby alone or standard AOSP. On stock,
  `TFA9894_CHAN_SELECTOR` changes with orientation (0 = correct
  horizontal); on GSI it stays at −1, never set automatically. Stock
  `tinymix` TFA_CHIP_SELECTOR 0 = all speakers; GSI 1–2 = only the 2
  upper speakers; stock PCM channels 4, GSI 2. Dolby expects stereo only
  (0x3); quad 0x33 is rejected; GSI speaker calibration values are all
  zeros. Forcing `persist.vendor.audio.speaker.prot.enable=true` killed
  ALL sound and made video stutter (Lycurgus #1356); empty-mounting
  `vendor.dolby.hardware.dms@2.0.so` froze the tablet (PointStable #1351).
  The TFA fix (§1) works around this without touching rotation.

## 2. Stylus fixes

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| `/proc/support_pen` command | `echo '1,1' > /proc/support_pen` as root, alt `1,0`; screen off/on after | No file — shell command | 🟡 REPORTED | May–Oct 2025 |
| polipan's stylus Magisk module | `magisk-tb371fc-stylus.zip` (3.4 KB); stylus persists, no Termux | No URL in sources | 🟡 REPORTED | May–Sep 2026 |
| `TB371FC-Stylus.zip` (4 KB) | Stylus module for the ZUI 17.0.313 port (Bunnies, st=1400) | No URL in sources (4PDA attachment) | ⚪ UNVERIFIED | Oct 2025–Dec 2026 |
| AP500U vendor fix | `vendor.img` + `odm.img`; flash in FastbootD | [wdfiles.ru/Oye2](https://wdfiles.ru/Oye2) (200, Dec 6, 2026) | 🟡 REPORTED | Oct–Nov 2025 |

- **`/proc/support_pen` — conflict:** works on GSI **in DSU mode only**
  (Leo); works on stock after Magisk root (Anh_Tran194) but **resets after
  reboot** — autostart script claimed, no text/link in sources. The **same
  GSI via fastboot/TWRP does NOT work** (Oct 2025 log: pen no connect).
  This tablet's `nvt_support_pen_set(state, version)` expects **2
  parameters**; the Legion build expects 1 (st=1480). Stylus button fails
  in note-taking apps.
- **polipan's module:** works perfectly on ZUI 16.0.474 and Evolution X
  10.7 GSI via DSU; persists. (XDA p.70.)
- **`TB371FC-Stylus.zip`:** **untested** (aalexanderr rebuild, 4PDA st=1800).
- **AP500U vendor fix:** AP500U stylus connection fixed (Nov 9 changelog).
  AP501U owners asked to test — no result in sources.
- **AP501U ≈ AP500U (lddnsk, 4PDA st=1520, #1531–1533, Dec 2025):**
  AP501U is effectively the same stylus as AP500U, just a newer revision;
  stylus-detection problems exist on the 2023 model for any model, unknown
  cause. What is said about AP500U most likely applies to AP501U too — but
  only empirically, ideally having both models. The separate stylus-files
  (vendor) link was reported broken (mudly, #1534); lddnsk gave the
  working link: [wdfiles.ru/Oye2](https://wdfiles.ru/Oye2) (#1535) — the
  same link already listed for the AP500U vendor fix above.
- **Stylus on stock 474 — failure (Feb 27, 2025, rafa333, st=1140):**
  stylus connects, battery shown, button reacts, but **no response to the
  screen**; reinstalling the module, on lower firmware too, did not help.
  Bunnies: Leyr reportedly fixed this in latest versions — **unresolved**.
- **XPen stylus cursor (Feb 10, 2025, ibobak, st=1120):** cursor not
  displayed on ZUI 16.0.474; works on other Android devices. No answer.
  🟡 REPORTED (problem report, not a fix).

## 3. Bunnies TB371FC-Fix.zip (keyboard / camera, Magisk)

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| `TB371FC-Fix.zip` v1 (25.24 MB), v2 (26.69 MB) | Magisk modules fixing magnetic keyboard (and camera colours) on ported builds | 4PDA attachments 34232137 / 34232737 — no direct URL in sources | 🟡 REPORTED | Oct 2025 |

- **Source:** Bunnies (st=1440); tester iSailren.
- **Works:** main typing keys work; with v2, volume/power-off keys work and
  the touchpad settings menu appeared.
- **Doesn't work:** function keys and programmable APP1/APP2 keys still
  dead after both versions (on stock, APP1/APP2 could be bound in
  Settings); v1 regression — keyboard name disappeared in Settings.
  Camera after v1: Video and Smart Focus colours correct, Photo and
  Documents modes blue tint; fix promised, no confirmation in v2.
- **Warning:** have the anti-bootloop module ready before installing.

## 4. Video drivers (Magisk module / recovery zip)

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| `A65X-819.2.zip` (60.97 MB, ＶL A D, st=1620) | Newer Adreno driver, May 25, 2025, v819.2, Vulkan 1.4 Mesa Freedreno; install via recovery | No URL in sources | 🟡 REPORTED | Mar 2026 |

- **Works:** gain in 3DMark ≤2%; OEM camera/UI fine; tablet faster than on
  ZUI 15 with the driver installed (Nickcs).
- **Doesn't work:** new video drivers in Magisk broke the Settings app on
  664 (deleting them fixed it). Video-driver module: delete `system.prop`
  inside it or bootloop (Infinity X GSI). Install the anti-bootloop module
  **before** Magisk video-driver modules.

## 5. Language / russification

### 5a. SetEdit / CtsPreconditions method (method 2)

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| `CtsPreconditions.apk` (+ `CtsPreconditionsMOD_v04.apk`, 8.4 KB) + SetEdit | Change system language on CN ROMs: install APK, edit `system_locales` in SetEdit (desired locale first), reboot; language must be Chinese first; **never re-set via Settings afterwards** | No URL in sources (attached XDA p.41) | 🟡 REPORTED | 2024 |

- **Source / works (XDA: Ledesma90, Saumer, Gelee111):** works even
  locked; Spanish 95% on 474; German success on locked 575 (de-DE before
  en-US).
- **Doesn't work:** battery icon disappears (known bug; fixes temporary;
  `unfu**ZUI` LSPosed module claimed as a fix). The `zhzh` method breaks
  Prime Video — use Language Settings.apk instead. Method 1 and Method 2
  both documented; 490 has no method. Blocked from 440 in one report
  (Saumer: worked until 405). ZUI 16 mostly fixes language.

### 5b. APatch russification modules

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| `ZUI_RUSSIAN_NOGAPPS.zip` (133.92 MB) | APatch russification, no GApps (user95123) | [4PDA download](https://4pda.to/forum/dl/post/31075881/ZUI_RUSSIAN_NOGAPPS.zip) (403 via curl Dec 6, 2026 — bot-guard) | 🟡 REPORTED | Jul 2024 |
| `RUSSIAN.ZIP` + video driver + anti-bootloop | APatch modules; code if prompted: `xiaoxin2023`; "1 button" mode in anti-bootloop | No URLs in sources | 🟡 REPORTED | Jul–Oct 2024 |
| `ZUI16_RUSSIAN_MOD_170924` / `…_171024.zip` | ZUI 16 russification mods | No URLs in sources | 🟡 REPORTED | Sep–Oct 2024 |

- **Source:** Bunnies / V L A D S. / user95123 (st=160, st=360, st=820).
- **Works:** `ZUI_RUSSIAN_NOGAPPS.zip` installed without GApps — all normal.
  `ZUI16_RUSSIAN_MOD_170924` worked only from the second installation.
- **Doesn't work:** `ZUI16_RUSSIAN_MOD_171024.zip` bootloops AllexBast
  16.0.430; AP500U unsupported there. APatch links in the topic header
  reported broken (Jul 2024).
- **Correction from st=160 (Jul 2024):** "664" firmware is NOT Russian by
  itself — it is stock 664 with patched boot for APatch; Russian comes only
  from the APatch modules afterwards.

### 5c. Other language tools

| Tool | Notes | Status | Date seen |
|---|---|---|---|
| MoreLocale2 (`morelocale-2_4_5.apk`, 4.1 MB) | `adb shell pm grant … CHANGE_CONFIGURATION`; keeps battery icon (nunits) | 🟡 REPORTED | 2024 |
| Language Settings.apk | Use instead of the zhzh method (breaks Prime Video) | 🟡 REPORTED | 2024 |
| LSEC russification | No-root russification for pseudo-globals (st=940) | 🟡 REPORTED | 2024 |
| ZuiTranslator Magisk module (V3.1.5) | ZUI 15/16, needs 405 framework files (XDA p.33); updated Jul 14, 2025; [repo](https://github.com/leyrshroud/ZuiTranslator) (200) · [V3.1.5](https://github.com/leyrshroud/ZuiTranslator/releases/tag/V3.1.5) (200) | 🟡 REPORTED | Jul 2025 |
| Korean debloat program (dwas_sns) | Windows program, deletes China/Lenovo/ZUI/theme apps; fixes 575 Google Basic Services; skip Wi-Fi in setup | 🟡 REPORTED | May 2024 |

## 6. Root modules (Magisk / APatch)

| Module / tool | Notes | Status | Date seen |
|---|---|---|---|
| Magisk (patched boot.img) | **Patch the original boot on the tablet via Magisk/APatch** — externally patched boot may cause reboot loops; patched boot must match exact version + slot. Wrong/other boot hangs at `writing boot_a` (riffer, Feb 17, 2025, st=1120). **Patch-your-own-boot warning** (papa.top, st=1140): nobody knows how ready-made patched boots were patched — patch your own. | 🟡 REPORTED | Feb 2025–Dec 2026 |
| APatch / APatchLite_10765 | `APatchLite_10765_10765-release-signed.apk` (6.35 MB) — only build guaranteed for correct module operation with Infinity X 3.2 GSI. Modules unavailable when OverlayFS is disabled. | 🟡 REPORTED | Jul 2025 |
| Anti-bootloop module | Install before video-driver modules / Bunnies fix; disable via volume keys if it hangs; "1 button" mode. | 🟡 REPORTED | 2024–2025 |
| `liboemcrypto_DRM_Disabler_v1.5.zip` / `liboemcryptodisabler` (hzy132) | Makes video apps work at L3 — **trade-off: drops L1 → L3**. Netflix workaround: open, wait for error, close, repeat 3×. Drive file ID `1nsSwYopirgusn6aBMgSrV76VAOxMAqYF` (no full URL — do not guess). | 🟡 REPORTED | Dec 2024 |
| PlayIntegrityFix v18.6 | Certification module; enable Zygisk, clear Play Market cache, wait a minute (Bunnies, Feb 25, 2025). **Link DEAD:** [v18.6 release](https://github.com/chiteroman/PlayIntegrityFix/releases/tag/v18.6) returns **404** (Dec 6, 2026). **Conflict:** XDA p.63 said "no solution found"; Bunnies reported certification achieved with v18.6 — both shown. | 🔴 DEAD | Feb 2025 |
| `ZUI_MOD.zip` (1.26 MB) | Magisk module by Bunnies (Feb 25, 2025, st=1140). Play Market works, no VPN needed to sign in. | 🟡 REPORTED | Feb 2025 |
| `magisk_474.img.txt` (96 MB) | Magisk-patched boot image for firmware 474; `fastboot flash boot magisk_474.img.txt` or via TWRP (Bunnies, Feb 25, 2025). **Prefer patching your own boot.** Unreachable from this host (curl timeout Dec 6, 2026) — **not confirmed dead**. | 🟡 REPORTED | Feb 2025 |
| Play Market (latest) | 4PDA topic link only, no direct file: [topic 203803](https://4pda.to/forum/index.php?showtopic=203803) (403, bot-guard) | 🟡 REPORTED | Feb 2025 |

## 7. Debloat (stock ZUI)

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| vaddy1 scripts: `touch_fix v5.2` + `zui_debloat v4.9.2` | Magisk v30.7 + Termux, `FREE_767_MAGISK.zip`, Google Play 51.2.34 APK; debloat Chinese ZUI 16.0.474 | No URLs in sources (Yandex Disk, st=1680) | 🟡 REPORTED | Oct 2024–Jun 2026 |
| ZUI16 ADB debloat recipe | ~110 lines `adb shell pm uninstall --user 0 …` (XDA p.49, rayone) | No URL in sources | 🟡 REPORTED | Oct 2024 |

- **Works:** vaddy1 scripts disable thermal throttling / animations /
  verification, force ru-RU, two-reboot + English→Chinese→English sequence.
  ADB debloat: install Google Play first, enable Developer options + USB
  debugging.
- **Warnings:** **AI-assembled — review before running.** Minimal testing,
  breaks ZUI theme changes. **Do NOT disable `com.lenovo.ue.device` or
  `com.zui.safecenter`** — loses hardware acceleration (UDS / Real Time
  Engine). Debloat v3.0 re-enables both. Removing PackageInstaller = bootloop.
  Files/Cloud deletable; Gallery linked to Camera; only 5 stock apps remain
  after one debloat, everything works smoothly (Not_Bed).

## 8. Other fixes

| Fix | Notes | Status | Date seen |
|---|---|---|---|
| Hidden Dolby Atmos equalizer | Via `Activity_Launcher.zip`; native Dolby inactive on built-in speakers on 474 | 🟡 REPORTED | 2025 |
| 4-speaker fix for customs | The working fix is the TFA Profile fix (§1). papa.top's Q706F global 1.5.3 plays all 4 speakers. | 🟡 REPORTED | Feb 2025 |
| Touch freeze workaround | Game Assistant workaround claimed, disputed by lddnsk | ⚪ UNVERIFIED | 2025 |
| Wi-Fi 5 GHz fix | Manually change router channel (Ch. 48, XDA p.32) | 🟡 REPORTED | Jun 2024 |
| Lenovo One auto-Bluetooth | Disable in Settings > Freestyle on a neighbouring device | 🟡 REPORTED | 2025 |
| Smoothness tweaks | Forced GPU rendering + disable all animations + disable window-level blur in dev options (st=1620) | 🟡 REPORTED | 2025 |
| Battery icon fix | `unfu**ZUI` LSPosed module (root, Zygisk, LSPosed) — claim only | ⚪ UNVERIFIED | 2024 |
| Charging limit | Linux port has 80/75% charge limit; on Android, AAC charge limit claimed via root | ⚪ UNVERIFIED | 2024 |
| DSU dual-boot (AOSP 15/16) | Stock ZUI Developer options → DSU Sideloader downloads AOSP 15/16 with/without GApps; switch via notification shade. **Cannot choose system at boot** ([cyber], Feb 6, 2025). | 🟡 REPORTED | Feb 2025 |
| Lenovo Software Fix (PC app) | Official Lenovo PC app — covered in `recovery-tools.md` §7: reports **device not supported**. Do not rely on it. | 🔴 BROKEN | Jan 2025 |

## 9. Safety rules that apply to everything above

1. **Never relock the bootloader.** Command disabled; forcing it has
   hard-bricked a device (rotation sensor permanently broken).
2. **Widevine L1 is gone on an unlocked tablet and does not come back.**
   Magisk "L1" modules only spoof the reported level; Netflix still plays SD.
3. **Back up `persist`, `super`, `boot`, `recovery` before anything.**
   Bunnies (st=1140, Feb 2025): anyone with an unlocked tablet should dump
   persist. Marko has no pre-unlock EDL/persist backup — step zero.
4. **ZUI 15.0.440 is the rescue firmware** (proven brick-recovery base,
   QFIL + testpoint if needed) — not a daily-driver ROM.
5. **Wrong `abl` is the hardest brick.** Never flash another device's
   `abl`/`xbl`; never reboot if `abl`/`xbl` flashing errored.
6. **Do not disable `com.lenovo.ue.device` or `com.zui.safecenter`**
   when debloating (loses hardware acceleration).
7. **Patch your own boot** from your own firmware; do not trust ready-made
   patched boot images of unknown provenance.
8. **Do not flash other people's `super` / `vendor_boot` images**, and do
   not check "Erase All Before Download" in QFIL (linked to bootloops).

---
*Sources: XDA 4642987 (71/71 pp.), XDA 4643112 (3/3), 4PDA 1086877
(sweep in progress; st=1120, st=1140 read Dec 6, 2026 via device browser),
`~/workspace/tb371fc-linux-analysis/RESOURCES.md` and `ANALYSIS.md`.
Link liveness checked by HEAD request Dec 6, 2026. Nothing here has been
flashed or tested by the catalog author.*
