# Modules & fixes

Magisk / APatch modules, stylus and speaker fixes, video drivers, language
/ russification and debloat for the TB371FC. **Review any AI-assembled or
third-party script before running it** — several entries below carry that
warning in the sources.

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

---

## 1. TFA 4-speaker fix for GSI / customs — THE key GSI fix

- **Version:** Magisk module `TB371FC_TFA_Profile_Fix.zip` (9.84 KB)
- **Source / author:** qianxu (4PDA st=1740, #1755); confirmed by Dimonneori.
- **Link:** Google Drive file ID `10YpLBx1AshM1YbFrv6VMNnKefPQI2KIS`
  (full URL not in the saved sources — **do not guess it**).
- **What it is / for:** Add
  `<ctl name="TFA Profile" value="voice_nonRotation" />` (~line 2760) to
  `/vendor/etc/mixer_paths_qrd.xml` → **all 4 speakers work fully on GSI
  and ZUXOS**.
- **Works (Reported — confirmed by two users):** All 4 speakers work
  fully on GSI and ZUXOS (qianxu + Dimonneori confirmation).
- **Background:** Before this fix (Oct 2025) there was NO working GSI
  speaker fix; the Dolby/audioflinger rebuild theory (libaudioflinger
  loads `vendor.dolby.hardware.dms@2.0.so`, `IDms::init` 4-channel,
  `routeStream AUDIO_CHANNEL_OUT_QUAD` → ioctl `/dev/tfa98xx`) was
  proposed, unproven, with Lycurgus to test. See `gsi.md` for the
  channel-map diagnosis.
- **Date seen:** Jul–Sep 2026.

## 2. Stylus fixes

### 2a. `/proc/support_pen` command (DSU-only)

- **Version:** Shell command, no file.
- **Source / author:** perillamint / Leo (XDA pp.33, 62–63); Bunnies
  (4PDA st=1440).
- **Command:** `echo '1,1' > /proc/support_pen` (as root / `adb shell su`),
  alt `1,0`. Screen off/on after running it (perillamint guide).
- **What it is / for:** Enables the Lenovo Precision Pen 2/3 (AP500U)
  on GSI and on stock after root.
- **Works (Reported):** Works on GSI **in DSU mode only** (Leo: "Just
  tried it and it works"); works on stock after Magisk root (Anh_Tran194
  confirms) but **stops after reboot** — the setting resets; an
  autostart script was claimed (Gemini-advised), no script text/link in
  sources. On global/Chinese builds the stylus "works without fuss" per
  lddnsk. Stylus button fails in note-taking apps.
- **Doesn't work (Reported):** Same GSI via fastboot/TWRP — command
  suddenly doesn't work. Stylus on GSI not working even with module
  (Oct 2025 log: `[NVT-ts] nvt_support_pen_set_nfc... The pen no
  connect`). This tablet's `nvt_support_pen_set(state, version)` expects
  **2 parameters**; the Legion build expects 1 — removing the 2nd
  parameter and recompiling makes it work like Legion (4PDA st=1480).
- **Date seen:** May–Oct 2025.

### 2b. polipan's stylus Magisk module

- **Version:** `magisk-tb371fc-stylus.zip` (3.4 KB)
- **Source / author:** polipan (XDA p.70).
- **Link:** No URL in saved sources.
- **What it is / for:** Makes the stylus persist — no Termux needed.
- **Works (Reported):** Stylus works perfectly on ZUI 16.0.474 and on
  Evolution X 10.7 GSI via DSU; persists.
- **Date seen:** May–Sep 2026.

### 2c. TB371FC-Stylus.zip (ZUI 17 port)

- **Version:** `TB371FC-Stylus.zip` (4 KB)
- **Source / author:** Bunnies (4PDA st=1400).
- **Link:** No URL in saved sources (attached in the 4PDA post).
- **What it is / for:** Stylus module for the ZUI 17.0.313 port.
- **Works:** **Untested** (aalexanderr rebuild, 4PDA st=1800).
- **Date seen:** Oct 2025 – Dec 2026.

### 2d. AP500U vendor fix (ZUI 17 port)

- **Version:** `vendor.img` + `odm.img` (wdfiles.ru/Oye2)
- **Source / author:** Bunnies (4PDA st=1400).
- **Link:** https://wdfiles.ru/Oye2 (given verbatim). Flash in FastbootD:
  `fastboot flash vendor vendor.img`, `fastboot flash odm odm.img`.
- **What it is / for:** AP500U stylus on/off fix for the ZUI 17 port.
  AP501U owners asked to test.
- **Works (Reported):** AP500U stylus connection fixed (Nov 9 changelog).
- **Date seen:** Oct–Nov 2025.

## 3. Bunnies TB371FC-Fix.zip (keyboard / camera, Magisk)

- **Version:** v1 (25.24 MB), v2 (26.69 MB, "add everything")
- **Source / author:** Bunnies (4PDA st=1440, #1443/#1453); tester iSailren.
- **Link:** 4PDA attachment IDs 34232137 (v1) / 34232737 (v2) — no direct
  URL in sources.
- **What it is / for:** Magisk modules fixing the magnetic keyboard (and
  camera colours) on ported builds.
- **Works (Reported):** Main typing keys work; with v2, volume/power-off
  keys work and the touchpad settings menu appeared/worked.
- **Doesn't work (Reported):** Function keys and programmable APP1/APP2
  keys still dead after both versions (on stock, APP1/APP2 could be bound
  in Settings); v1 regression — keyboard name disappeared in Settings >
  Stylus and keyboard > Physical keyboard. Camera after v1: Video and
  Smart Focus colours correct, Photo and Documents modes blue tint; fix
  promised, no confirmation in v2.
- **Warnings:** Have the anti-bootloop module ready before installing;
  disable via volume up/down keys if it hangs.
- **Date seen:** Oct 2025.

## 4. Video drivers (Magisk module / recovery zip)

- **Version:** Newer driver May 25, 2025 v819.2, Vulkan 1.4 Mesa
  Freedreno, `A65X-819.2.zip` (60.97 MB)
- **Source / author:** ＶL A D (4PDA st=1620); video-driver Magisk module
  (various).
- **Link:** No URL in saved sources ("reinstall only the driver from the
  ＶL A D link, touch nothing else").
- **What it is / for:** Updated Adreno GPU drivers; install via recovery
  as an update.
- **Works (Reported):** Gain in 3DMark ≤2%; OEM camera/UI fine; with the
  video driver installed the tablet became faster than on ZUI 15 (Nickcs).
  Adreno driver update claimed (no tutorial/source, unanswered).
- **Doesn't work (Reported):** New video drivers in Magisk broke the
  Settings app on 664 (deleting them fixed it). Video-driver module:
  delete `system.prop` inside it or bootloop (Infinity X GSI).
  Install the anti-bootloop module **before** Magisk video-driver modules.
- **Date seen:** Mar 2026 (driver May 25, 2025).

## 5. Language / russification

### 5a. SetEdit / CtsPreconditions method (method 2)

- **Version:** `CtsPreconditions.apk` (+ `CtsPreconditionsMOD_v04.apk`,
  8.4 KB) + SetEdit app.
- **Source / author:** XDA (Ledesma90, Saumer, Gelee111); 4PDA.
- **Link:** No URL in saved sources (`CtsPreconditions.apk` 1.2 MB
  attached in XDA p.41).
- **What it is / for:** Change system language on CN ROMs. Install
  CtsPreconditions.apk, edit `system_locales` in SetEdit (desired locale
  first, e.g. `en-US,zh-Hans-CN,zh-Hant-TW,zh-Hant-HK`), reboot. Tablet
  language must be Chinese for the field to appear; **never re-set
  language via Settings afterwards**.
- **Works (Reported):** Works even locked; Spanish 95% on 474
  (`es-ES-zhzhzh`); German success on locked 575 (de-DE before en-US).
- **Doesn't work (Reported):** Battery icon disappears (known bug; fixes
  are temporary; `unfu**ZUI` LSPosed module claimed as a fix — root,
  Zygisk, LSPosed, module APK). The `zhzh`-suffix method breaks Prime
  Video — use Language Settings.apk instead. Method 1 (langcode+zhzh
  6-digit) and Method 2 both documented; 490 has no method. Language
  change blocked from 440 in one report (Saumer: worked until 405).
  SetEdit locale line can be added via the "+" button (4PDA st=1720).
  ZUI 16 mostly fixes language.
- **Date seen:** 2024 throughout.

### 5b. APatch russification modules (RUSSIAN.ZIP etc.)

- **Version:** `RUSSIAN.ZIP`, video driver, anti-bootloop modules;
  `ZUI_RUSSIAN_NOGAPPS.zip` (133.92 MB, user95123);
  `ZUI16_RUSSIAN_MOD_170924`, `ZUI16_RUSSIAN_MOD_171024.zip`
- **Source / author:** Bunnies / V L A D S. / user95123 (4PDA st=160,
  st=360, st=820).
- **Link:** `ZUI_RUSSIAN_NOGAPPS.zip`:
  https://4pda.to/forum/dl/post/31075881/ZUI_RUSSIAN_NOGAPPS.zip
  (given verbatim). Other modules: no URLs in sources.
- **What it is / for:** APatch modules for Russian language + video
  driver + anti-bootloop (choose "1 button" mode in anti-bootloop).
  APatch code if prompted: `xiaoxin2023`.
- **Works (Reported):** `ZUI_RUSSIAN_NOGAPPS.zip` installed without
  GApps — all normal. `ZUI16_RUSSIAN_MOD_170924` worked only from the
  second installation (bokl757, both tablets).
- **Doesn't work (Reported):** `ZUI16_RUSSIAN_MOD_171024.zip` bootloops
  AllexBast 16.0.430; AP500U unsupported there. APatch links in the topic
  header reported broken (Jul 2024). The last russification module
  "restores something" per V L A D S., but no such choice found in the
  ZUI 15 module — apparently ZUI 16 only.
- **Date seen:** Jul–Oct 2024.

### 5c. Other language tools

| Tool | Notes | Status |
|---|---|---|
| MoreLocale2 (`morelocale-2_4_5.apk`, 4.1 MB) | `adb shell pm grant jp.co.c_lis.ccl.morelocale android.permission.CHANGE_CONFIGURATION`; keeps battery icon (nunits). | Reported |
| Language Settings.apk | Use instead of the zhzh method (Prime Video breaks with zhzh). | Reported |
| LSEC russification | No-root russification for pseudo-globals (4PDA st=940). | Reported |
| ZuiTranslator Magisk module | ZUI 15/16, needs 405 framework files (XDA p.33). | Reported |
| Korean debloat program (dwas_sns) | Windows program, deletes China/Lenovo/ZUI/theme apps; fixes 575 Google Basic Services not working; skip Wi-Fi in initial setup; Pen & Keyboard settings uninstalled, no reinstall answer. | Reported |

## 6. Root modules (Magisk / APatch)

| Module / tool | Notes | Status |
|---|---|---|
| Magisk (patched boot.img) | Standard root; patch the original boot **on the tablet** via Magisk/APatch — externally patched boot may cause reboot loops. Patched boot must match exact version + slot. | Reported |
| APatch / APatchLite_10765 | APatch root; `APatchLite_10765_10765-release-signed.apk` (6.35 MB) is the only build guaranteed for correct module operation with Infinity X 3.2 GSI. APatch modules unavailable when OverlayFS is disabled in the kernel. | Reported |
| Anti-bootloop module | Install before video-driver modules / Bunnies fix; disable via volume up/down keys if it hangs; choose "1 button" mode. | Reported |
| liboemcrypto disabler / `liboemcrypto_DRM_Disabler_v1.5.zip` | Magisk module; makes video apps work at L3 (trade-off: drops L1 → L3). Netflix/Max workaround: open Netflix, wait for error, close, repeat 3× — then works at L3. Google Drive file ID `1nsSwYopirgusn6aBMgSrV76VAOxMAqYF` (full URL not in sources). | Reported |
| `liboemcryptodisabler` (hzy132, Magisk v27) | Makes all video apps work, "of course in L3". | Reported |
| PlayIntegrityFix / Konabess | Rooted gaming setup on ZUI 16.474 (Patr1ck31); Konabess GPU undervolt works, OC cap 683 MHz. Play Integrity: **no solution found** (XDA p.63). | Reported |
| Google Entertainment Space on 474 | Via a Magisk module, name unresolved on the page. | Unverified |
| `ZUI_RUSSIAN_NOGAPPS` | See §5b. | Reported |
| Magisk Modules Catalog | 4PDA posts by nedorazrab0 #122728086 and Alohaa666 #130358403 (cited — verify before use). | Reported |

## 7. Debloat (stock ZUI)

- **Version:** vaddy1 scripts: `touch_fix v5.2` + `zui_debloat v4.9.2`,
  Magisk v30.7 + Termux, `FREE_767_MAGISK.zip`, Google Play 51.2.34 APK
  (4PDA st=1680); ZUI16 ADB debloat recipe, ~110 lines
  `adb shell pm uninstall --user 0 …` (XDA p.49, rayone); Korean debloat
  program (dwas_sns, §5c).
- **Source / author:** vaddy1 (4PDA); rayone (XDA).
- **Link:** No URLs in saved sources for the vaddy1 scripts (Yandex Disk
  links listed without URLs in st=1680).
- **What it is / for:** Debloat Chinese ZUI 16.0.474 ("fastest" per vaddy1);
  touch fix + debloat.
- **Works (Reported):** vaddy1 scripts disable thermal throttling /
  animations / verification, force ru-RU, two-reboot +
  English→Chinese→English sequence. ADB debloat: install Google Play
  first, enable Developer options + USB debugging, run commands optionally
  as `.bat` in platform-tools.
- **Doesn't work / warnings (Reported):** **AI-assembled — review before
  running.** Debloat recipe: minimal testing, breaks ZUI theme changes.
  **Do NOT disable `com.lenovo.ue.device` or `com.zui.safecenter`** —
  disabling loses hardware acceleration (see README). Debloat v3.0
  re-enables both. Do NOT disable `com.lenovo.ue.device` (UDS/Real Time
  Engine). Removing PackageInstaller via ADB = bootloop.
  Files/Cloud deletable; Gallery linked to Camera; only 5 stock apps
  remain after one debloat, everything works smoothly (Not_Bed).
- **Date seen:** Oct 2024 – Jun 2026.

## 8. Other fixes

| Fix | Notes | Status |
|---|---|---|
| Hidden Dolby Atmos equalizer | Via `Activity_Launcher.zip` (second Dolby branch, desktop shortcut) — "luxurious equalizer"; native Dolby inactive on built-in speakers on 474. Dolby hidden menu via Activity Launcher (Y700 post). | Reported |
| 4-speaker fix for customs | Listed in 4PDA header Misc; the working fix is the TFA Profile fix (§1). papa.top's Q706F global 1.5.3 plays all 4 speakers in two players. | Reported |
| Touch freeze workaround | Game Assistant workaround claimed, disputed by lddnsk (4PDA st=1640). | Unverified |
| Wi-Fi 5 GHz fix | Manually change router channel (Channel 48 reported, XDA p.32). | Reported |
| Lenovo One auto-Bluetooth | Disable in Settings > Freestyle on a neighbouring device; maybe Additional settings > Lenovo laboratory (lddnsk). | Reported |
| Smoothness tweaks | Forced GPU rendering + disable all animations + disable window-level blur in developer options (4PDA st=1620). | Reported |
| Battery icon fix | `unfu**ZUI` LSPosed module (root, Zygisk, LSPosed) — claim only. | Unverified |
| Charging limit | Linux port has 80/75% charge limit; on Android, AAC charge limit claimed via root (XDA p.23, "claimed only"). | Unverified |
