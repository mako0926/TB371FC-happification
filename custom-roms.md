# Custom ROMs (ported / non-stock Android)

Last verified: 2026-12-06. Device: Lenovo Xiaoxin Pad Pro 12.7 2023
(TB371FC, Snapdragon 870, bootloader unlocked, Widevine L1 already lost).
Android ROMs that are neither stock ZUI nor Treble GSIs — ports of other
devices' ROMs and custom builds. For TB-Q706F global ports, see
`global-ports.md`. For GSIs, see `gsi.md`. Cross-checked against
`~/workspace/tb371fc-linux-analysis/RESOURCES.md` and `ANALYSIS.md`.

**Status labels:** ✅ WORKING = author's own device test or multiple
independent confirmations. 🟡 REPORTED = one or more users say it works,
not independently verified. ⚪ UNVERIFIED = claimed, no test evidence, or
reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

> ⚠️ **Safety first:** **Relock is impossible** (command disabled;
> forcing it has hard-bricked a device and permanently broken the
> rotation sensor). Unlock already cost Widevine L1. **Back up
> persist/super/boot/recovery before flashing anything**; wrong `abl` is
> the hardest brick. ZUI 15.0.440 is the proven rescue firmware
> (QFIL/EDL). Do not flash a port over a mismatched base — several ports
> below require a specific ZUI version underneath.

## 1. ZuxOS (ZUX OS) v1.1.478 — port 🟡 REPORTED

- **Version:** ZUX OS v1.1.478 (Android 15 port, stock-like UI).
- **Source / author:** Port by tem4230 (Google Drive folder "rom"); port
  provenance **undocumented** — polipan found it on a Russian website;
  "who made it / what was improved" unanswered (XDA p.69, May 2026).
- **Timeline (new, 4PDA st=1140):** Bunnies expected ZUX OS "in March
  2025" (Feb 27, 2025) — and on Feb 25, 2025 he said he was **staying on
  ZUI because he could not solve the speaker problem on ports**. The
  port as tested appeared Apr–Jun 2026 (XDA pp.66–71). Read Dec 6, 2026.
- **Install:** via TWRP (flash twrp.img to both slots, format data,
  install zip, wipe Dalvik) or Windows batch with USB debugging. TWRP
  built in (4PDA st=1640).
- **Works (reported):** "Everything works great" / "everything I need
  works" (several users); stable 2-day test; Pen 2 stylus works
  unmodified; **native AP500U + AP501U stylus, no Magisk/APatch modules
  needed** (4PDA st=1640, st=1700); better than stock A15
  (overlay/multitasking, Wi-Fi/BT, stylus); double-tap corrected; 4
  speakers work except for a 60/120 Hz screen caveat; loud 4-speaker mode
  needs root.
- **Doesn't work (reported — conflicts are the norm for this ROM):**
  home-screen lag; UI refresh-rate switching broken (works in
  apps/settings); **only 2/4 speakers in some reports**; BT headphones
  interfere with Wi-Fi (also: BT headphones make Wi-Fi practically
  unusable); Dolby Atmos manual EQ missing even after Play fix; lower
  battery than 474; judged worse than 474 overall by one reviewer;
  touch sticks in games sometimes; **USB-debugging toggle crashes
  Settings; Play sign-in dead; SetEdit incompatible** (4PDA st=1700);
  one flash left a tablet Wi-Fi-less then bootloader-only; interface
  slow, icons not responding to 144/120 Hz, desktop lag (nunits —
  disputed by Amaynd: "everything works great, very stable"); stylus
  sometimes write-blocked (press power helps); AP501U stylus fails at
  144 Hz; Bluetooth pairs but drops; ZuxOS blocks ADB flashing of ZUI
  16.0.474 (return via QPST/EDL ≤15 min).
- **Warnings:** conflicting reports on speakers, lag and stability —
  treat every claim as one user's experience. "No big difference from
  ZUI 16" (polipan) — don't lose data to upgrade if satisfied with ZUI 16.
- **Date seen:** Feb 2025 (expectation) – Jun 2026 (tests).

## 2. ZUI 17.0.313 (beta 2.1) — port from TB320FC ⚪ UNVERIFIED

- **Version:** ZUI 17.0.313 beta 2.1 (aalexanderr rebuild on ZUI 17.0.356
  base + 16.0.474).
- **Source / author:** Port by Bunnies (4PDA st=1400, #1407); rebuilt by
  aalexanderr (4PDA st=1800, Oct–Dec 2026).
- **Install:** **only on top of latest ZUI 16.474** (do not re-flash 474
  if already on it); `adb reboot fastboot` then run the `.bat` (root or
  not); wipe recommended (`fastboot -w`); installs on slot B; anti-bootloop
  module first (4PDA topic 1281718 — no URL in sources). Unpack only
  with 7-Zip (packed ultra to fit the 3 GB limit).
- **Conflict — boot (unresolved):** glazunoff (4PDA st=1820, Dec 2026):
  "no Chinese bloat, fast, no shortcomings yet"; "pretty stable, holds
  battery well, works smoothly". **mk321 tried 4× and it would not
  boot.** androgen2007: "very poor/laggy, removed after hours, stock
  440→474 best." lddnsk: ZUI 17 buggy. **No resolution in sources —
  do not flash expecting it to work.**
- **Works (reported):** changelog Nov 4 — blur disabled, stable 60 Hz,
  display configs added, camera modes fixed, Legion 2025 boot animation;
  Nov 9 — double-tap on/off fixed, Bluetooth service v1.2, AP500U stylus
  connection fixed; Nov 14 — game assistant fixed. Camera works (macro
  mode crashes — no macro lens, hide it); video normal; 120 Hz smooth;
  ZUI 17 update "smoother, all languages". aalexanderr rebuild: 4
  speakers via `mixer_paths_qrd.xml`, camera no longer blue (removed
  YUV_PREVIEW, TABLET_ARC_HDR_SUPPORT), use GCam.
- **Doesn't work (reported):** camera photo mode only — white balance
  broken during shooting; photo colour cast green/blue, slightly blue
  after fix; AP500U pen button works but pen does not write/click (panel
  expects `persist.vendor.pen=1,1`, missing in Legion build, may be
  kernel-level); 60 Hz jerky inherited from Legion, no known fix; not all
  magnetic keyboard function keys work; Google Entertainment Space slows
  app drawer; wide-angle absent (Legion has 3 camera modules); Widevine
  prop shows L1 but integrity does not pass, streaming unverified; some
  games don't launch. **Telegram storage bug (Alllbopak, 4PDA st=1520,
  #1529, Dec 2025, quoting Bunnies Oct 29, 2025):** Telegram cannot save
  photos to gallery and cannot install APKs from itself, all permissions
  granted, as if it does not see storage — unresolved. Early `.bat` bug
  (`vbmeta_%SLOT%`, partition has no slot) caused errors/bootloop until
  Bunnies fixed the `.bat` files; missing `vbmeta.img` caused a logo hang
  (fixed by flashing vbmeta + full reset). vaddy1's long failed-flash saga
  (st=1580/1600): resize/no-space errors, stuck in fastboot on COM5, no
  ADB, no button exit; unresolved at page end.
- **Warnings:** stylus module `TB371FC-Stylus.zip` (4 KB) — **untested**
  (aalexanderr). Install the anti-bootloop module before Magisk
  video-driver modules. `vbmeta.img` (64 KB) if the build lacks vbmeta.
- **Date seen:** Oct 2025 – Dec 2026.

## 3. HyperOS 🔴 BROKEN / DEAD

- **Version:** HyperOS 1.0.2.0 (header entry); HyperOS 2.0.209-TB371fc.zip
  (tested build).
- **Source:** 4PDA header (separate topic 1073502). **Two conflicting
  post IDs are cited in the sources** (p=137054221 and p=129275118) —
  both listed in the link table; neither verified as the correct one.
- **Works / doesn't work:** HyperOS 2.0.209 — **bootloop even after
  `fastboot -w`**, unstable/Bluetooth problems (XDA p.66, Apr 2026).
  MIUI excellent but Side Toolbox disabled/missing. HyperOS 3.0
  requested, not shared, no network when SELinux enforcing.
- **Date seen:** Apr 2026 (header entry); read Dec 6, 2026.

## 4. Aurora ROM ⚪ UNVERIFIED

- **Version:** "Aurora" (Avrora) — no version number in sources.
- **Source:** mentioned by papa.top / Slavik_69RUS (4PDA st=460,
  Sep 24, 2024; read Dec 6, 2026). No link in saved sources.
- **Reports:** Slavik_69RUS installed it; during installation there was
  something about a link to Google, but the checkbox on the link would
  not activate for him. papa.top says it is probably the only firmware
  he has not installed; suggests trying Aurora and, during installation,
  giving a link to Google — "they write that it picks up Google".
- **Why ⚪:** a single vague install anecdote, no working-state report,
  no link, no version. Not a usable recommendation.

## 5. ColorOS (Android 15) port ⚪ UNVERIFIED

- **Version:** ColorOS, Android 15 port — no version number in sources.
- **Source:** found on a Chinese website, shared on PixelDrain (XDA
  p.67, Apr–May 2026). No direct file URL on the page in sources.
  Credentials were posted publicly in XDA #1322 — **do NOT reuse them**.
- **Works / doesn't work:** no test reports in the saved sources.
  Read Dec 6, 2026.

## 6. Bunnies Legion-based ZUI port 🟡 REPORTED

- **Version:** Legion-based ZUI port (no version number in sources).
- **Source:** Bunnies (4PDA st=1480, Nov 2025). MEGA link only (per
  papa.top) — see link table; liveness not verified (no response to HEAD).
- **Works (reported):** BT-headphone video buffer-overflow bug claimed
  fixed; double-tap on/off fixed; Bluetooth version updated.
- **Doesn't work (reported):** will not install over papa.top's version
  (version mismatch); likely needs a wipe because it identifies as
  Legion, not Xiaoxin "S". 4-speaker solution exists but not done —
  Dolby Atmos upmixes 2ch to 4 speakers, absent on GSI.
- **Warnings:** back up apps via TWRP or Titanium Backup before switching.
- **Date seen:** Nov 2025; read Dec 6, 2026.

## 7. Custom 16.474 by lddnsk (QFIL layout) ⚪ UNVERIFIED

- **Version:** Custom 16.474 (QFIL layout). lddnsk, 4PDA post #140670302
  (Mar–May 2026). Same post ID is cited for both this custom and the
  stock ZUI 16.0.474 QPST listing — **verify before use**.
- **What:** a different device's firmware, global, not Chinese — a port,
  not an original Lenovo global ROM. No test reports in the saved sources.
  Read Dec 6, 2026.

## 8. "First custom" — stock 15.0.664 + APatch 🟡 REPORTED

- **Version:** based on stock ZUI 15.0.664 (Android 13), APatch root
  included, no Chinese apps, fastboot localization.
- **Source:** 4PDA header ("Pervyy custom"), post p=130749475 (Jun–Jul
  2024). Firmware file named in post:
  `TB371FC_CN_OPEN_USER_Q00028.1_T_ZUI_15.0.664_ST_240414.zip`.
- **Works (reported):** flashed via fastboot over pseudo-global 306
  with stock recovery left intact; multiple users confirmed success
  (r_fortis, PaulAK, Jun 2024); factory reset from the tablet menu
  reported safe (predatorsk) but patches must be re-applied after reset.
  Note: "664" firmware itself is NOT Russian — Russian comes only from
  the APatch modules (RUSSIAN.ZIP, video driver, anti-bootloop, code
  `xiaoxin2023` if prompted).
- **Install details (dsafrrot, 4PDA st=60, #72, Jun 2024):** requirements
  unlocked bootloader, USB debugging, Lenovo drivers; run `Flashall.bat`
  (USB 3 rear port fastest); after flashing install RUSSIAN.ZIP, video
  driver, anti-bootloop module ("1 button" mode), APatch code
  `xiaoxin2023`. Flashes **both A/B slots**. **No OTA** — new versions are
  flashed manually the same way; its localisation patches conflict with
  other localisation patches. A clean stock 664 variant without
  root/Russian also exists. The Drive file linked in the post now returns
  404 (Dec 6, 2026) — see link table.
- **Doesn't work (reported):** reboot at 15% battery / enabling
  power-saving mode, tied to patched boot.img/Magisk (also seen with
  APatch custom); no face unlock; header APatch links reported broken
  (Jul 2024); OTA updates excluded on this build (super modified, slot A
  partitions zeroed, vbmeta patched — applying OTA risks a brick).
- **Conflict — APatch missing? (4PDA st=80, #93–101, Jun 2024,
  unresolved):** flatchy and orelvn report after flashing it there is no
  APatch app, no Russian language, everything Chinese/English, and many
  Chinese apps still present. dsafrrot insists APatch IS installed — it
  opens via a desktop button or a swipe-up gesture — and tells them to
  read the installation instruction. Two users vs the author; unresolved.
  See also `global-ports-customs.md` §9 — same build, same 🟡 label.
- **Date seen:** Jun–Jul 2024; read Dec 6, 2026.

## Link table

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| ZuxOS Drive folder "rom" | tem4230's ZuxOS source folder (no specific zip filename in sources) | [Drive folder 1CEfFHh31BrgyZ5FWYlzFLfBIE9PeBawx](https://drive.google.com/drive/folders/1CEfFHh31BrgyZ5FWYlzFLfBIE9PeBawx) | ✅ live (200) | Dec 6, 2026 |
| ZuxOS 4PDA header post | ZuxOS header entry, p=138580721 | [4PDA post 138580721](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=138580721) | ⚪ guarded — 403 to curl (Cloudflare); content read via device browser | Dec 6, 2026 |
| ZUI 17 main download | Bunnies ZUI 17.0.313 download | [wdfiles.ru/Ovdl](https://wdfiles.ru/Ovdl) | ✅ live (200) | Dec 6, 2026 |
| ZUI 17 updated link | Bunnies ZUI 17 updated download | [wdfiles.ru/Otuk](https://wdfiles.ru/Otuk) | ✅ live (200) | Dec 6, 2026 |
| ZUI 17 vendor/AP500U fixes | Vendor + AP500U fix files | [wdfiles.ru/Oye2](https://wdfiles.ru/Oye2) | ✅ live (200) | Dec 6, 2026 |
| ZUI 17 4PDA header post | ZUI 17 header entry, p=136993586 | [4PDA post 136993586](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=136993586) | ⚪ guarded — 403 to curl (Cloudflare); content read via device browser | Dec 6, 2026 |
| HyperOS header post (a) | HyperOS entry, p=137054221 | [4PDA post 137054221](https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=137054221) | ⚪ guarded — 403 to curl; post ID conflicts with (b), verify | Dec 6, 2026 |
| HyperOS header post (b) | HyperOS entry, p=129275118 | [4PDA post 129275118](https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=129275118) | ⚪ guarded — 403 to curl; post ID conflicts with (a), verify | Dec 6, 2026 |
| Custom 16.474 / stock 474 QPST | lddnsk custom 16.474 and stock 474 QPST share post ID 140670302 | [4PDA post 140670302](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=140670302) | ⚪ guarded — 403 to curl; same ID cited for two items, verify | Dec 6, 2026 |
| Bunnies Legion ZUI port | MEGA folder/file (verbatim from sources) | [mega.nz folder XKIGmY7L](https://mega.nz/folder/XKIGmY7L#Xp89aZNB_z3k2MrunKuvSQ/file/mT5XFIBY) | no response to HEAD (000); liveness not verified | Dec 6, 2026 |
| "First custom" post | Stock 15.0.664 + APatch, p=130749475 | [4PDA post 130749475](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=130749475) | guarded — Cloudflare; content read via device browser | Dec 6, 2026 |
| "First custom" Drive file | "First custom with root" Drive file (dsafrrot, 4PDA st=60, #72) | [Drive file 1f7sE3WU1o1DqzZ3ZcX8eM5nP9qR2sT4](https://drive.google.com/file/d/1f7sE3WU1o1DqzZ3ZcX8eM5nP9qR2sT4/view) | DEAD — 404 (Dec 6, 2026) | Jun 2024 |
| ZuiTranslator | Russian-translation Magisk module by leyrshroud (cited 4PDA st=1140, Feb 2025) | [leyrshroud/ZuiTranslator](https://github.com/leyrshroud/ZuiTranslator) | live (200) | Dec 6, 2026 |
| PlayIntegrityFix v18.6 | Device-certification module, cited 4PDA st=1140 (Feb 2025) | [PlayIntegrityFix v18.6](https://github.com/chiteroman/PlayIntegrityFix/releases/tag/v18.6) | DEAD — 404 (tag/release gone) | Dec 6, 2026 |

**Not verified / not in sources:** no full URL for the second ZuxOS Drive
file ID `1U4vXvEII2Jo4` (4PDA st=1640); no full URL for the aalexanderr
ZUI 17 rebuild Drive file ID `1710oSyYrdGdAht0Rusx-2_s0kFFyEJ6n`; no URL
for the Yandex Disk ZUI 17 re-upload (4PDA post #139918050, cited only).
Do not guess URLs. The 4PDA st=1140 note that Bunnies stayed on ZUI over
the unresolved port speaker problem (Feb 2025) predates the Oct 2026 TFA
Profile speaker fix — see `gsi.md` section 8.
