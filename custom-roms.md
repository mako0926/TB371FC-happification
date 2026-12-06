# Custom ROMs (ported / non-stock Android)

Android ROMs that are neither stock ZUI nor Treble GSIs — ports of other
devices' ROMs and custom builds. For TB-Q706F global ports, see
`global-ports.md`. For GSIs, see `gsi.md`.

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

---

## 1. ZuxOS (ZUX OS) v1.1.478 — port

- **Version:** ZUX OS v1.1.478
- **Source / author:** Port by tem4230 (Google Drive folder "rom"); port
  provenance undocumented (polipan found it on a Russian website; "who made
  it / what was improved" unanswered).
- **Link:** Google Drive folder ID `1CEfFHh31BrgyZ5FWYlzFLfBIE9PeBawx`
  (full URL: https://drive.google.com/drive/folders/1CEfFHh31BrgyZ5FWYlzFLfBIE9PeBawx
  — given verbatim in XDA p.66). A second ZuxOS Drive file ID
  `1U4vXvEII2Jo4` was posted in 4PDA st=1640 (full URL not in sources).
  4PDA header post:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=138580721
  (post ID 138580721, cited in sources).
- **What it is / for:** Android 15 port, stock-like UI; install via TWRP
  (flash twrp.img to both slots, format data, install zip, wipe Dalvik)
  or Windows batch with USB debugging. TWRP built in (per 4PDA st=1640).
- **Works (Reported):** "Everything works great" / "everything I need
  works" (several users); stable 2-day test; Pen 2 stylus works unmodified;
  **native AP500U + AP501U stylus, no Magisk/APatch modules needed**
  (4PDA st=1640, st=1700); better than stock A15 (overlay/multitasking,
  Wi-Fi/BT, stylus); double-tap corrected; 4 speakers work except for a
  60/120 Hz screen caveat; loud 4-speaker mode needs root.
- **Doesn't work (Reported):** Home-screen lag; UI refresh-rate switching
  broken (works in apps/settings); **only 2/4 speakers** in some reports;
  BT headphones interfere with Wi-Fi (also: BT headphones make Wi-Fi
  practically unusable); Dolby Atmos manual EQ missing even after Play fix;
  lower battery than 474; judged worse than 474 overall by one reviewer;
  touch sticks in games sometimes; **USB-debugging toggle crashes
  Settings; Play sign-in dead; SetEdit incompatible** (4PDA st=1700);
  one flash left a tablet Wi-Fi-less then bootloader-only; interface slow,
  icons not responding to 144/120 Hz, desktop lag (nunits — disputed by
  Amaynd "everything works great, very stable"); stylus sometimes
  write-blocked (press power helps); AP501U stylus fails at 144 Hz;
  Bluetooth pairs but drops; ZuxOS blocks ADB flashing of ZUI 16.0.474
  (return via QPST/EDL ≤15 min).
- **Warnings:** Port source + 4-speaker status unanswered in places;
  conflicting reports are the norm for this ROM. Don't lose data to
  upgrade if satisfied with ZUI 16 — "no big difference from ZUI 16"
  (polipan).
- **Date seen:** Apr–Jun 2026.

## 2. ZUI 17.0.313 (beta 2.1) — port from TB320FC

- **Version:** ZUI 17.0.313 beta 2.1 (also referenced as ZUI 17.0.356 base
  in the aalexanderr rebuild)
- **Source / author:** Port by Bunnies (main post 4PDA st=1400, #1407);
  rebuilt by aalexanderr (4PDA st=1800).
- **Link:** Main download https://wdfiles.ru/Ovdl (given verbatim);
  updated link https://wdfiles.ru/Otuk (given verbatim); vendor/AP500U
  fixes https://wdfiles.ru/Oye2 (given verbatim). aalexanderr rebuild
  Drive file ID `1710oSyYrdGdAht0Rusx-2_s0kFFyEJ6n` (full URL not in
  sources). Yandex Disk re-upload via 4PDA post #139918050 (cited, verify
  before use). 4PDA header post:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=136993586
  (post ID 136993586, cited in sources).
- **What it is / for:** Ported global firmware from the TB320FC (Legion
  Tab). Install **only on top of latest ZUI 16.474** (do not re-flash 474
  if already on it); `adb reboot fastboot` then run the `.bat` (root or
  not); wipe recommended (`fastboot -w`); installs on slot B; anti-bootloop
  module first (4PDA topic 1281718 — no URL in sources).
- **Works (Reported):** Changelog Nov 4 — blur disabled, stable 60 Hz,
  display configs added, camera modes fixed, Legion 2025 boot animation;
  Nov 9 — double-tap on/off fixed, Bluetooth service v1.2, AP500U stylus
  connection fixed; Nov 14 — game assistant fixed. Camera works (macro
  mode crashes — no macro lens, hide it); video normal; 120 Hz smooth;
  "pretty stable, holds battery well, works smoothly"; glazunoff: "no
  Chinese bloat, fast, no shortcomings yet"; ZUI 17 update "smoother, all
  languages". aalexanderr rebuild: 4 speakers via `mixer_paths_qrd.xml`,
  camera no longer blue (removed YUV_PREVIEW, TABLET_ARC_HDR_SUPPORT),
  use GCam.
- **Doesn't work (Reported):** Camera photo mode only — white balance
  broken during shooting; photo colour cast green/blue, slightly blue
  after fix; AP500U pen button works but pen does not write/click (panel
  expects `persist.vendor.pen=1,1`, missing in Legion build, may be
  kernel-level); 60 Hz jerky inherited from Legion, no known fix; not all
  magnetic keyboard function keys work; Google Entertainment Space slows
  app drawer; wide-angle absent (Legion has 3 camera modules); Widevine
  prop shows L1 but integrity does not pass, streaming unverified; some
  games don't launch (Play Integrity suggestion untested). **mk321 tried
  4× and it would not boot** — direct conflict with glazunoff's praise.
  androgen2007: "very poor/laggy, removed after hours, stock 440→474
  best". Early `.bat` bug (`vbmeta_%SLOT%`, partition has no slot) caused
  errors/bootloop until Bunnies fixed the `.bat` files; missing
  `vbmeta.img` caused a logo hang (fixed by flashing vbmeta + full reset).
  ZUI 17 buggy per lddnsk (also Y700 Gen4 as ZUX 1.1). vaddy1's long
  failed-flash saga (st=1580/1600): resize/no-space errors, stuck in
  fastboot on COM5, no ADB, no button exit; unresolved at page end.
- **Warnings:** Unpack only with 7-Zip; packed with 7-Zip ultra to fit
  the 3 GB limit. Install the anti-bootloop module before Magisk
  video-driver modules. `vbmeta.img` (64 KB) if the build lacks vbmeta.
  Stylus module `TB371FC-Stylus.zip` (4 KB) — **untested** (aalexanderr).
- **Date seen:** Oct 2025 – Dec 2026.

## 3. HyperOS 1.0.2.0

- **Version:** HyperOS 1.0.2.0
- **Source / author:** 4PDA header (separate topic 1073502).
- **Link:** https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=137054221
  (post ID 137054221, cited in sources — verify before use). A second
  header listing gives:
  https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=129275118
  (post ID 129275118 — conflicting post IDs in the sources; both cited,
  verify before use).
- **What it is / for:** HyperOS port for the TB371FC.
- **Works / doesn't work:** HyperOS 2.0.209-TB371fc.zip — bootloop even
  after `fastboot -w`, unstable/Bluetooth problems (Reported, XDA p.66).
  MIUI excellent but Side Toolbox disabled/missing. HyperOS 3.0 requested,
  not shared, no network when SELinux enforcing.
- **Date seen:** Apr 2026 (header entry).

## 4. Aurora ROM

- **Version:** "Aurora" (Аврора) — no version number in sources.
- **Source / author:** Mentioned by papa.top / Slavik_69RUS (4PDA st=460).
- **Link:** No link in saved sources.
- **What it is / for:** A custom ROM tried by Slavik_69RUS.
- **Works / doesn't work (Reported):** During installation there was
  something about a link to Google, but the checkbox on the link would not
  activate for him. papa.top says it is probably the only firmware he has
  not installed; suggests trying Aurora and, during installation, giving a
  link to Google — "they write that it picks up Google".
- **Date seen:** Sep 2024.

## 5. ColorOS (Android 15) port

- **Version:** ColorOS, Android 15 port — no version number in sources.
- **Source / author:** Found on a Chinese website, shared on PixelDrain
  (XDA p.67).
- **Link:** No direct file URL on the page in sources. Credentials were
  posted publicly in XDA #1322 — **do NOT reuse them**.
- **What it is / for:** ColorOS port for Android 15.
- **Works / doesn't work:** No test reports in the saved sources.
- **Date seen:** Apr–May 2026.

## 6. Bunnies Legion-based ZUI port

- **Version:** Legion-based ZUI port (no version number in sources)
- **Source / author:** Bunnies (4PDA st=1480).
- **Link:** No link in saved sources. MEGA link only (per papa.top):
  mega.nz/folder/XKIGmY7L#Xp89aZNB_z3k2MrunKuvSQ/file/mT5XFIBY
  (given verbatim — verify before use).
- **What it is / for:** ZUI port based on the Legion build rather than
  Xiaoxin.
- **Works (Reported):** BT-headphone video buffer-overflow bug claimed
  fixed; double-tap on/off fixed; Bluetooth version updated.
- **Doesn't work (Reported):** Will not install over papa.top's version
  (version mismatch); likely needs a wipe because it identifies as Legion,
  not Xiaoxin "S". 4-speaker solution exists but not done — Dolby Atmos
  upmixes 2ch to 4 speakers, absent on GSI.
- **Warnings:** Back up apps via TWRP or Titanium Backup before switching.
- **Date seen:** Nov 2025.

## 7. Custom 16.474 by lddnsk (QFIL layout)

- **Version:** Custom 16.474 (QFIL layout)
- **Source / author:** lddnsk, 4PDA post #140670302 (cited in sources).
- **Link:** 4PDA post ID 140670302 — full URL not in saved sources;
  the 4PDA header also lists ZUI 16.0.474 QPST at
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=140670302
  (verify before use — the same post ID is cited for both).
- **What it is / for:** A different device's firmware, global, not
  Chinese — a port, not an original Lenovo global ROM.
- **Works / doesn't work:** No test reports in the saved sources.
- **Date seen:** Mar–May 2026.
