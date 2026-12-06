# Global ports & ported / custom stock-based ROMs

Last verified: 2026-12-06. Sources: 4PDA topic 1086877 (read Dec 5–6, 2026),
XDA sharing thread 4642987 (all 71 pages, read Dec 6, 2026), and
`~/workspace/tb371fc-linux-analysis/RESOURCES.md`.

Ports of another device's global firmware onto the TB371FC, and custom builds
based on stock ZUI. **There is no original Lenovo global ROM for the TB371FC
— every "global" here is a port**, usually from the TB-Q706F (Tab P12 Pro,
a different model — repeatedly conflated in the forums).

**Status labels:** ✅ WORKING = verified by the author's own device test or
multiple independent confirmations. 🟡 REPORTED = one or more users say it
works, not independently verified. ⚪ UNVERIFIED = claimed, no test evidence,
or reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

## ⚠️ Safety — read first

- **Relock is impossible** (command disabled; forcing it has hard-bricked
  a device). **Unlocking kills Widevine L1 permanently** — L1 will NOT work
  on any port; OTA does NOT work on any port.
- **Back up persist / super / boot / recovery first.** Marko has **no
  pre-unlock EDL/persist backup.**
- **Wrong `abl` = hardest brick.** Do NOT disable `com.lenovo.ue.device`
  or `com.zui.safecenter` when debloating.
- **1.5.2 update bricked tablets** (see §1) — do not install it.
- Switching stock ↔ port needs a wipe before AND after flashing.

---

## 1. TB-Q706F global port — Bunnies / whistlerw (v1.0–1.5.4) 🟡 REPORTED

- **Version:** v1.0, 1.2, 1.4, 1.5, 1.5.2, 1.5.3 (UPDATE_ONLY), 1.5.4
  (Lite + Full, Oct 13, 2024). **Post date:** Sep–Nov 2024.
- **What it is:** Port of the TB-Q706F global ROM (Android 13) onto the
  TB371FC. Full installs to both slots, any firmware; Lite is NOT for ZUI
  or 1.5.2 (Sep 26/29) — use Full. v1.5.3 UPDATE_ONLY is a fix pack, flash
  ONLY if 1.5.2 from Sep 29 is installed — not a separate firmware.
- **Works (Reported):** v1.5 installed as an update over 1.4; face unlock
  fixed (1.5.3/1.5.4); Files app added; GCam 8.8 replaces stock camera;
  AP500U full support (1.5.4); Hi-Fi; 30 volume steps; GPU drivers updated;
  security patch Aug 5, 2024; dock app pinning (port advantage over stock);
  stylus works (`.Guantanamera`); Bunnies: "works stably". Port 1.5.3
  updated to the 2025-01-01 security patch (papa.top, 4PDA st=1140,
  #1153, Feb 21, 2025); flashing from it is immediate, EDL recommended
  (Bunnies, #1155).
- **Doesn't work (Reported):** Sound unfinished — "just stereo", no
  Dolby/Atmos, "sounds like from a can"; Dolby UI present but does not
  work; not all speakers always. QS shade ("shtorka") settings editor works
  in 1.0, **broken in 1.2, 1.4, 1.5** (empty after pressing "pencil").
  Bunnies' Dolby Atmos patch blocks shade editing / crashes System UI.
  1.5 has a 5 GHz Wi-Fi config bug (vendor update promised "tomorrow").
  1.4 → 1.5 without wipe breaks Google Keyboard (fix: update it in Play
  Market). ZUI 16 settings crashes on the port (Privacy → Permissions,
  Default apps, installer errors — suspected russification module / Google
  update). Reports conflict: papa.top "slow/laggy", AnTuTu ~780k, camera
  asks reboot, one untranslated Safety item, flash hangs after `super`
  until manual bootloader reboot. Port is on A13 — Bunnies sees no point
  revisiting sound. 3DMark FPS 10–12 mentioned in passing. TB-Q706F port =
  cyclic reboot after logo for one user.
- **Face recognition (4PDA st=600, #607–608, Oct 2024):** broken in 1.5.2
  — crashes when setting up; Bunnies links it to the removed Lenovo
  services. Fixed in 1.5.3/1.5.4 (see Works above).
- **Battery dispute (4PDA st=720, #734–738, Oct 2024, unresolved):**
  Denchik777 measured port 1.5.2 vs ZUI 15.0.664 in several programs and
  found ZUI better "on average by 2×"; papa.top asked for objective
  program data and idle consumption; whistlerw reports 9–10 hours
  screen-on at 40% brightness on Bunnies' firmware (personal opinion);
  Bunnies: "1.5.3 fixed battery life."
- **Conflict — speakers on the port (unresolved):** papa.top (4PDA st=1120,
  #1130, Feb 4, 2025): "on global firmware 4 speakers work, do not mislead
  users". Bunnies (st=1140, #1156, Feb 25, 2025, P.S.): he is staying on
  ZUI because he **cannot solve the speaker problem on ports**. papa.top
  (st=1120, #1132): as far as he knows, on all GSIs only 2 speakers work.
  A later speaker fix (mixer_paths_qrd.xml TFA Profile, 4PDA st=1740) was
  verified on GSI + ZUXOS, not on this port. **"4 speakers on the 1.5.3
  port" is ⚪ UNVERIFIED.**
- **Warnings:** **1.5.2 update bricked tablets** — black screen + blinking
  backlight, PC not detecting; corrupted/empty slot A primary bootloaders;
  Bunnies temporarily **removed** the firmware after the second case. Do
  NOT update to 1.5.2. Flash in fastbootd, NOT manually entered bootloader
  (hangs). After flashing over Chinese ZUI and WITHOUT rebooting, WIPE DATA
  is mandatory. Kernel BPF/genfscon blocks a true global build — without
  kernel sources, little chance (Bunnies/PointStable).
- **Slot A/B dispute (unresolved, 4PDA st=580, Oct 2024):** whistlerw says
  the 706 port writes the same firmware to A+B but the A bootloader is
  buggy and 664 uses only slot B — duplicate working B into A first.
  Bunnies counters that 99% of customs flash to slot A, his A is fine,
  and 440 is "correct firmware". Two different 664 builds circulate.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| Port download | Bunnies/whistlerw port files | [tb371fc.freemyip.com](http://tb371fc.freemyip.com/tb371/q706f_port/) | ⚪ UNVERIFIED — HEAD unreachable (connection failed, twice, Dec 6, 2026); not proven dead | Sep–Nov 2024 |
| 1.5.4 UPDATE_ONLY | `TB371FC_664_ROW_V1.5.4_UPDATE_ONLY.zip` — GCam 8.8 update, NOT a separate firmware; flash only over 1.5.2 from Oct 9 or 1.5.3 (whistlerw, 4PDA st=720, #729, Oct 13, 2024) | [freemyip 1.5.4 UPDATE_ONLY](http://tb371fc.freemyip.com/tb371/q706f_port/TB371FC_664_ROW_V1.5.4_UPDATE_ONLY.zip) | ⚪ UNVERIFIED — HEAD unreachable (connection failed, Dec 6, 2026); not proven dead | Oct 2024 |
| 1.5.5 UPDATE_ONLY | `TB371FC_664_ROW_V1.5.5_UPDATE_ONLY.zip` — keyboard fix update; Lite OK, no wipe; hotkeys + almost all system keys work; touchpad-lock button still broken, App1=browser, App2 empty (whistlerw, 4PDA st=980, #985, Dec 6, 2024). Download reliability warned: host failed for some users, worked for whistlerw, then re-hosted to Google Drive (#988) | [freemyip 1.5.5 UPDATE_ONLY](http://tb371fc.freemyip.com/tb371/q706f_port/TB371FC_664_ROW_V1.5.5_UPDATE_ONLY.zip) | ⚪ UNVERIFIED — HEAD unreachable (connection failed, Dec 6, 2026); not proven dead | Dec 2024 |
| Drive alternative | Google Drive folder ID `1D8B4KJnFv3AavELwdyPIB14bN9xsogDO` | [Drive folder](https://drive.google.com/drive/folders/1D8B4KJnFv3AavELwdyPIB14bN9xsogDO) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Sep–Nov 2024 |
| 4PDA post | whistlerw/Bunnies post #132737943, install doc `tb371fc++to++q706f-11.doc` (80.5 KB) attached in 4PDA st=940 | [4PDA post #132737943](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=132737943) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Sep–Nov 2024 |

## 2. TB-Q706F global port v03 — AllexBast (deleted) 🔴 BROKEN / DEAD

- **Version:** `TB371FC_Port_Q706F_ROW_v03.7z`. **Post date:** Feb–May 2025.
- **What it is:** Earlier Q706F global port. AllexBast **deleted v03
  because it had bugs**; replacement is the Bunnies/whistlerw version
  above (Drive folder "tb371", ID
  `1D8B4KJnFv3AavELwdyPIB14bN9xsogDO`).
- **Works / doesn't work (Reported):** Flash via fastboot as 440, ignore
  error on launch; L1 will NOT work, OTA does NOT work, no sources.
- **Link:** No live link in sources — deleted by the author.

## 3. Ported global ROM — Note4_unlock 🟡 REPORTED

- **Version:** Ported global ROM (no version number in sources).
  **Post date:** Jul 2024.
- **What it is:** Ported global ROM; needs 664 stock first, unlocked
  bootloader, USB debugging; GPU/sound optimisation, RW, all languages.
- **Works (Reported):** None confirmed.
- **Doesn't work (Reported):** 144 Hz does NOT work; stylus/keyboard
  unchecked; one user (Brinat) got a **dark screen, worse than bootloop,
  bootloader screen invisible** — no fix on the page. TradingView
  Chinese-only. Magnetic keyboard white screen in Office apps, no answer.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| Port link 1 | Note4_unlock port (#724) | [wdfiles.ru/4QQCf](https://wdfiles.ru/4QQCf) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Jul 2024 |
| Port link 2 | Second wdfiles link, XDA p.37, same author — treat as separate, unverified link | [wdfiles.ru/mjYv](https://wdfiles.ru/mjYv) | 🟡 REPORTED — HEAD 200 on retry, Dec 6, 2026 | Jul 2024 |

## 4. Bunnies port TB371FC_ROW_PORT_12.6 (= q706f with root) 🟡 REPORTED

- **Version:** `TB371FC_ROW_PORT_12.6`. **Post date:** Sep 2024.
- **What it is:** Identified on the page as **q706f, only with root**
  (papa.top). Installed from 306 russified, unlocked, in ~10 minutes per
  Tom's instructions.
- **Works (Reported):** Installed OK, looks as in Tom's screenshot.
- **Doesn't work (Reported):** A 682 MB update arrived but will not install,
  even forced — "not critical". Whether the update installs on plain q706f
  (which has an error on launch) or needs a custom build — unanswered.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| Drive folder | `TB371FC_ROW_PORT_12.6` files | [Drive folder](https://drive.google.com/drive/folders/1f11rH4zMFigfyAlqbeScNFF_NoVCje1W?usp=sharing) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Sep 2024 |

## 5. ZUI 17.0.313 beta port (TB320FC) ⚪ UNVERIFIED

- **Version:** ZUI 17.0.313 beta 2.1, ported global from TB320FC; rebuild by
  aalexanderr on base ZUI 17.0.356 + 16.0.474 (4PDA st=1800, Oct–Dec 2026).
  **Post date:** Oct–Dec 2026.
- **What it is:** Android 15-based port; 4 speakers via
  mixer_paths_qrd.xml, camera no longer blue, GCam recommended; stylus
  `TB371FC-Stylus.zip` 4 KB UNTESTED.
- **Conflict — does it boot?** *For:* glazunoff praised beta 2.1 (no
  Chinese bloat, fast, no shortcomings yet); vaddy1: smoother, all
  languages. *Against:* mk321 tried 4x and it would not boot;
  androgen2007: very poor/laggy, removed after hours, stock 440→474 best.
  **Reports conflict — do not treat as working.**
- **Bugs (Reported):** Camera photo-mode white balance broken; wide-angle
  absent (Legion has 3 modules); Widevine prop L1 but integrity does not
  pass, streaming unverified; AP500U pen button works but pen does not
  write/click (panel expects `persist.vendor.pen=1,1`, missing in Legion
  build); 120 Hz smooth, 60 Hz jerky inherited from Legion; not all
  magnetic keyboard function keys work; some games don't launch.
  **Telegram storage bug (Alllbopak, 4PDA st=1520, #1529, Dec 2025,
  quoting Bunnies Oct 29, 2025):** on ZUI 17.0.313 beta 2.1, Telegram
  cannot save photos to gallery and cannot install APKs from itself, all
  permissions granted, as if it does not see storage — unresolved.
- **Link:** No direct URL in the saved sources (Drive folder ID
  `1710oSyYrdGdAht0Rusx-2_s0kFFyEJ6n` cited in 4PDA st=1800; full URL not
  in sources — do not guess). ⚪ UNVERIFIED — not checkable.

## 6. ZUX OS v1.1.478 🟡 REPORTED

- **Version:** ZUX OS v1.1.478. **Post date:** Apr–Jun 2026 (XDA p.66;
  4PDA st=1660/1680/1700).
- **What it is:** Stock-like Android 15 port; install via TWRP (flash
  twrp.img to both slots, format data, install zip, wipe Dalvik) or
  Windows batch with USB debugging. Source: tem4230 Drive folder "rom"
  (ID `1CEfFHh31BrgyZ5FWYlzFLfBIE9PeBawx`); provenance undocumented
  (Russian website).
- **Works (Reported):** Stable 2-day test; Pen 2 stylus works unmodified;
  native AP500U + AP501U stylus; better than stock A15 (multi-window,
  Wi-Fi/BT, stylus); "everything I need works".
- **Doesn't work (Reported):** Only 2/4 speakers; loud 4-speaker mode
  needs root; home-screen lag; UI refresh-rate switching broken (works in
  apps/settings); BT headphones interfere with Wi-Fi; Dolby Atmos manual
  EQ missing even after Play fix; lower battery than 474; USB debugging
  toggle crashes Settings; Play sign-in dead for one user; one flash left
  a tablet Wi-Fi-less then bootloader-only.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| ZUX OS Drive | tem4230 Drive folder "rom" (no specific zip filename in sources) | [Drive folder](https://drive.google.com/drive/folders/1CEfFHh31BrgyZ5FWYlzFLfBIE9PeBawx) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Apr–Jun 2026 |

---

*Custom stock-based builds (AllexBast, dsafrrot, First custom, 664_RUS, pseudo-global 306, DSU GSIs): see [global-ports-customs.md](global-ports-customs.md).*
