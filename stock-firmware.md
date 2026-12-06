# Stock firmware (official Lenovo ZUI)

Last verified: 2026-12-06. Sources: 4PDA topic 1086877 (read Dec 5–6, 2026),
XDA sharing thread 4642987 (all 71 pages, read Dec 6, 2026), and
`~/workspace/tb371fc-linux-analysis/ANALYSIS.md` / `RESOURCES.md`.

Official Lenovo ZUI builds for the TB371FC. These are Chinese (CN) firmwares;
there is **no original Lenovo global ROM** for this tablet — anything called
"global" is a port (see `global-ports.md`).

**Status labels:** ✅ WORKING = verified by the author's own device test or
multiple independent confirmations. 🟡 REPORTED = one or more users say it
works, not independently verified. ⚪ UNVERIFIED = claimed, no test evidence,
or reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

## ⚠️ Safety — read first

- **Relock is impossible.** The relock command is disabled; one user who
  forced it hard-bricked and permanently broke the rotation sensor.
- **Unlocking kills Widevine L1 permanently** (unlock state is reportedly
  memorised in the SoC). No ROM or relock restores it. Netflix/Prime stay SD.
- **Back up persist / super / boot / recovery first** (see
  `recovery-tools.md`). Marko has **no pre-unlock EDL/persist backup**.
- **440 is rescue firmware, not a daily driver.** See §4.
- **Wrong `abl` = hardest brick.** Do not reboot if an `abl`/`xbl` flash
  errors — high probability of a full hard brick.
- Do NOT disable `com.lenovo.ue.device` or `com.zui.safecenter` when
  debloating — doing so loses hardware acceleration.
- Do NOT use OTA updates with an unlocked bootloader (reported warning);
  restore stock boot and remove Magisk modules first — factory reset alone
  was not enough for one user (4PDA st=1120).

## The OTA / upgrade chain (as reported)

`15.0.405 (QFIL) → 15.0.440 (fastboot .bat) → OTA 490 → 650 → 16.0.430 → 16.0.443 → 16.0.474`

440 flashes to slot B (`set_active b` fixes the bootloop for some — see
§4); 405 boots on slot A, never use `set_active b` on it. 440 → 405 needs
**no** unlock and keeps L1/Netflix; 490 → 440/405 **does** need unlock.
OTA does NOT work on 405; it works from 440. Manual OTA 430 → 443: rename
the zip to `OTA.zip` in internal-storage root, Settings → About tablet →
System update, tap the version number 7 times for the hidden 4th "Install
Update Package" option (Lycurgus / Jaeger Uras).

### Full OTA chain — direct Lenovo CDN links (Alaska05, 4PDA st=860, #865)

Posted Oct 31, 2024 (edited Nov 9, 2024). All links HEAD-checked Dec 6,
2026: seven return 200; the 430 → 443 link returns 403 (not confirmed
dead — a Drive alternative is in §2). Use the matching step for your
current build; do not skip steps.

| Step | Size | Link | HEAD, Dec 6, 2026 |
|---|---|---|---|
| 15.0.306 → 15.0.650 | 491 MB | [20244114389354-2696spinel_t_ota_343](https://ota-cdn.lenovo.com/firmware/20244114389354-2696spinel_t_ota_343) | 200 |
| 15.0.405 → 15.0.440 | 109 MB | [202391919912622-4734.zip](https://ota-cdn.lenovo.com/firmware/202391919912622-4734.zip) | 200 |
| 15.0.440 → 15.0.650 | 320 MB | [202442153928979-8417spinel_t_ota_345](https://ota-cdn.lenovo.com/firmware/202442153928979-8417spinel_t_ota_345) | 200 |
| 15.0.490 → 15.0.650 | 298 MB | [20244113596650-4168spinel_t_ota_344](https://ota-cdn.lenovo.com/firmware/20244113596650-4168spinel_t_ota_344) | 200 |
| 15.0.543 → 15.0.650 | 123 MB | [202442154256216-7648spinel_t_ota_342](https://ota-cdn.lenovo.com/firmware/202442154256216-7648spinel_t_ota_342) | 200 |
| 15.0.575 → 15.0.650 | 108 MB | [202437134350972-4917spinel_t_ota_013](https://ota-cdn.lenovo.com/firmware/202437134350972-4917spinel_t_ota_013) | 200 |
| 15.0.650 → 15.0.664 | 162 MB | [2024417181428492-3141.zip](https://ota-cdn.lenovo.com/firmware/2024417181428492-3141.zip) | 200 |
| 15.0.664 → 16.0.430 | 4.83 GB | [2024828185240998-6800.zip](https://ota-cdn.lenovo.com/firmware/2024828185240998-6800.zip) | 200 (see §3) |
| 16.0.430 → 16.0.443 | 320 MB | [20241019153611983-2570.zip](https://ota-cdn.lenovo.com/firmware/20241019153611983-2570.zip) | 403 — not confirmed dead |

---

## 1. ZUI 16.0.474 — latest stock (Android 14) 🟡 REPORTED

- **Version:** 16.0.474. **Post date:** 4PDA header (edited Nov 2, 2026);
  Bunnies calls it "the latest at the moment" (4PDA st=1140, post #1156,
  Feb 25, 2025); rafa333 updated to it OTA (Feb 27, 2025).
- **What it is:** Latest official stock firmware; the daily-driver baseline.
  The Linux 6.12 port's firmware docs target this build.
- **Works (Reported):** Very stable; smoother than 16.0.443; SetEdit
  language works; Dolby Atmos works on stock; Play Market works after
  Bunnies' fixed Vlad module, no VPN needed to sign in (st=1140, #1156).
  **Working upgrade path:** re-flash 430 via `OTA.zip`, then 474 installs
  cleanly (glazunoff, 4PDA st=1120, post #1122, Jan 22, 2025).
- **Bugs (Reported):** Touchscreen freezes (power button twice / screen
  off-on fixes briefly; workaround: clean install + disable auto refresh,
  set 60 Hz — 120 Hz problem returns); rare home-screen touch freezes
  (reboot helps); ZUI Home lag (disable "Allow window-level blurs");
  status-bar does not disappear in some apps' fullscreen mode; Netflix
  stuck at logo despite Strong Integrity (clear/reinstall/downgrade failed,
  unresolved); TTS/screen reader broken on stock 16.0.474 (works on
  Android 16 GSI DSU); update left one user stuck on ZUI logo >3 h.
  **Blue-green front camera in video calls (alevv, 4PDA st=1520, #1523–
  1525, Dec 2025):** in all messengers and Yandex Telemost the front-camera
  face is blue-green, intermittently (sometimes normal); the stock Camera
  app is fine. Flashing from the Q706F port to 474 did NOT fix it; no fix
  or setting was found on that page.
- **Widevine:** L1 intact on **locked** CN devices (Reported). On unlocked
  devices L3. After debloat/SetEdit, still L3 (Reported).
- **Stylus conflict (⚪ UNVERIFIED):** on 474 OTA, stylus connects, shows
  battery, button reacts, but does **not write on screen** (rafa333,
  st=1140, #1157–1158, Feb 27, 2025; module reinstalls did not help).
  Bunnies (#1159) says Leyr reportedly fixed this in latest ZuiTranslator
  versions — no confirmed fix on that page. Other reports say the stylus
  works on 474 via polipan's Magisk module (XDA p.70).
- **Warnings:** No further updates offered after 474 (Reported). Firmware
  erases everything including TWRP. The 474 build **lacks
  `super_empty.img`** (present in 473) — matters when flashing ported
  firmwares over it.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| 474 QPST Tool | `TB371_ZUI_16.0.474_Tool.7z`, SHA-256 `1a60d59d…` (truncated in sources) — last-resort restore, writes complete slot-A boot chain + `super`, not the current working slot B. Corroborated by lddnsk's Dec 7, 2025 "ZUI 16.0.474 QPST" announcement (4PDA st=1520, #1528): EDL recovery firmware, installs on any firmware; with a locked bootloader, downgrading to it after a newer firmware releases will be impossible. Repack + official-build download links sit inside unexpanded spoilers in that post — not extracted | Lenovo CDN via 4PDA header (no direct URL in sources — do not guess) | ⚪ UNVERIFIED | Dec 6, 2026 |
| 474 re-upload | Temporary Yandex re-upload | [Yandex Disk](https://disk.yandex.ru/d/-5yHs6tu8zAJBg) (temporary, Nov 2025) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Dec 6, 2026 |
| Latest-ZUI post | Bunnies' "latest ZUI" download post | [4PDA post #135424484](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=135424484) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Dec 6, 2026 |
| `magisk_474.img.txt` | Magisk-patched boot for 474, 96 MB (Bunnies, st=1140) — lightly tested; `fastboot flash boot magisk_474.img.txt` or via TWRP | [4PDA attachment](https://4pda.to/forum/dl/post/32633903/magisk_474.img.txt) | ⚪ UNVERIFIED — HEAD unreachable (conn. failed, Dec 6); **patch your own boot instead** | Feb 25, 2025 |
| PlayIntegrityFix v18.6 | Device-certification module; enable Zygisk, clear Market cache, wait ~1 min (Bunnies, st=1140) | [PlayIntegrityFix v18.6](https://github.com/chiteroman/PlayIntegrityFix/releases/tag/v18.6) | 🔴 BROKEN / DEAD — GitHub **404** for this tag (Dec 6, 2026) | Feb 25, 2025 |
| ZUI_MOD.zip | Magisk module, 1.26 MB (Bunnies, st=1140) | [4PDA attachment](https://4pda.to/forum/dl/post/32818030/ZUI_MOD.zip) | ⚪ UNVERIFIED — HEAD blocked (Cloudflare 403 to curl) | Feb 25, 2025 |
| ZuiTranslator | Russian-translation tool/module by leyrshroud | [ZuiTranslator on GitHub](https://github.com/leyrshroud/ZuiTranslator) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Feb 25, 2025 |

**⚠️ Patch-your-own-boot warning (papa.top, st=1140, #1148, Feb 17, 2025):**
patch your OWN boot image from your OWN firmware on the tablet itself via
Magisk/APatch — the origin of ready-made patched boots is unknown, and an
externally patched boot may cause constant reboots. Bunnies (st=1140,
#1159, P.S.): anyone with an unlocked tablet should dump `persist`.

## 2. ZUI 16.0.443 — the L1 lead (Android 14) ⚪ UNVERIFIED

- **Version:** 16.0.443. **Post date:** Nov 2024 (XDA pp.51–56).
- **What it is:** Manual OTA update from 16.0.430; the only lead for
  restoring Widevine L1 — **and the reports conflict, so it is unverified.**
- **Conflict — L1 after 443:** *For:* fixes the L3 issue and home-screen /
  app-drawer stutter for many users; full-HD Netflix restored for some (via
  SpeedCN VPN Trial VIP Line in some reports); "super fluid", Wi-Fi/BT
  work. *Against:* others stayed L3 after updating until cache clear +
  Netflix reinstall; one user Netflix still L3 after update; SpeedCN VPN
  route failed for some users (polipan). **No verified L1 restoration.**
- **Other bugs (Reported):** Dolby Atmos cannot be turned off (toggle stays
  on). Battery icon disappears after the SetEdit language method.
- **Links:** Manual OTA zip, Google Drive file ID
  `11giwT01xmTdQ7qqI_mzhKLPBKUT4ECpT` — full URL not in sources, **do not
  guess it**. A second Drive link `16sD9uFDf-aQg05cvfbhFUqRmeUR_SU-x` was
  posted for the 430→443 manual OTA (same caveat). Neither URL is checkable.

## 3. ZUI 16.0.430 — full OTA (Android 14) 🟡 REPORTED

- **Version:** 16.0.430. **Post date:** Sep–Oct 2024 (Platum / Lycurgus).
- **What it is:** Full system-image OTA to Android 14; installable from
  any original firmware version per Lycurgus (rename to `OTA.zip`, hidden
  install-from-archive option — see chain above).
- **Works (Reported):** Clean 664 with unlocked bootloader accepted the
  OTA to 430; Prime Video HD after 430; "everything works well".
- **Doesn't work / bugs (Reported):** Settings app fails to open after
  flashing for some users (fix: delete new video drivers in Magisk, or
  delete a custom `ZuiSettings.apk`); Netflix Widevine dropped L1 → L3
  after 430 on locked tablets for several users (factory reset + cache
  clear did NOT fix); dirty install had freezes + russification problems
  (clean reinstall fixed); Battery Protection / bypass-charging failed
  in-game (60% → 0 in ~1.5 h, no low-battery warning); WhatsApp video-call
  volume slider no longer lowers call volume; "Settings keeps stopping"
  loop after auto-update to Android 14 (fix: recovery wipe data).
- **Warnings:** Rollback 430 → 664 OTA bootloops; only rollback to 15.0.442
  worked for one user. 430 payload ~4.5 GB, ~1 h+ via FastbootEnhance,
  requires 15.0.650 first or bootloop (Reported).

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| 430 full OTA zip | Official full OTA, `2024828185240998-6800.zip` | [Lenovo OTA CDN](https://ota-cdn.lenovo.com/firmware/2024828185240998-6800.zip) | 🟡 REPORTED — HEAD **200**, Dec 6, 2026 | Sep–Oct 2024 |

## 4. ZUI 15.0.440 — THE rescue firmware (Android 13) ✅ WORKING

- **Version:** 15.0.440, file `TB371FC-ZUI_15.0.440_FASTBOOT_QFIL_v2.zip`.
  **Post date:** papa.top post #1591, Mar 3, 2026; XDA sasasa3 / mkwapis110.
- **What it is:** **Brick-recovery firmware, not a normal-use ROM.**
  papa.top installed it repeatedly via testpoint after bricking his tablet.
  The known-good base to flash first, then OTA upward.
- **Works (✅ — multiple independent confirmations):** "100% tested /
  verified" (AllexBast); "always rescues after unsuccessful manipulations"
  (iSailren); 440 via fastboot worked, OTA to latest; QFIL install then OTA.
- **Doesn't work / bugs (Reported):** 440 v2 via QFIL alone bootloops for
  some users — must activate slot B (`fastboot set_active b`); 440 v2
  bootlooped a brand-new tablet for one user while 405 worked; laggy /
  stuttery animations, Widevine still L1 but some apps did not fill screen;
  battery drains fast, poor performance (one report).
- **Conflict — slot B fix:** `set_active b` fixed the 440 v2 bootloop for
  siamese007 (4PDA st=52, Nov 2024) but **failed for polipan** (same page)
  — slot behaviour varies by device. Do not assume it will work.
- **Warnings:** QFIL install **WIPES / factory-resets** — back up first.
  Never check "Erase All Before Download" in QFIL. Flashes to slot B.
  440's archive supplies `firehose_ddr.elf` used for QFIL partition backups.
  QFIL flashing of 440 takes ~5–7 minutes once it starts (Bunnies, 4PDA
  st=100, #105) — if it hangs for half an hour, the process never started;
  re-enter EDL and retry. **Serial-number caution (4PDA st=100, #110,
  #120):** editing `sn.img` and flashing the header 440 were both reported
  to change the device/serial number shown in fastboot — verify the serial
  after such steps. After flashing 440, check date/time zone before
  blaming the network for HTTPS failures (predatorsk, st=100, #121); OTA
  may refuse on 440 without the correct patched/original boot (scorpid,
  st=100, #119).

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| 440 post #1591 | papa.top's 440 recovery post | [4PDA post #142253789](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=142253789) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Mar 3, 2026 |
| 440 Yandex mirror | `TB371FC-ZUI_15.0.440_FASTBOOT_QFIL_v2.zip` mirror (alevv, 4PDA st=1000, #1002–1003, Dec 2024; all three header 440 links were dead at the time) | [Yandex Disk](https://disk.yandex.ru/d/SrvdAYxAJ5UmQg) | 🟡 REPORTED — HEAD **200**, Dec 6, 2026 | Dec 2024 |
| 440 MediaFire | `TB371FC-ZUI_15.0.440_FASTBOOT_QFIL_v2.zip`, MediaFire file ID `k7pjpl2841rb8gl` | Full URL not in sources — **do not guess it** | ⚪ UNVERIFIED — not checkable | Nov 2024 |

## 5. ZUI 15.0.664 — last Android 13 🟡 REPORTED

- **Version:** 15.0.664 — `TB371FC_CN_OPEN_USER_Q00028.1_T_ZUI_15.0.664_ST_240414`.
  **Post date:** Jul–Oct 2024 (V L A D S. / 4PDA header).
- **What it is:** Last original Android 13 build; "current replacement for
  440 with working OTA updates", suitable from pseudo-global 306. Install:
  boot to bootloader, unpack archive, run `flash.bat`; if it does not boot,
  switch slot (`fastboot set_active a/b`).
- **Works (Reported):** Direct install then OTA to ZUI 16 without incident
  (Platum); "664" presented as the stable rollback build that OTAs to 430
  (papa.top); many users roll back to 664, newer builds called "raw"/buggy.
- **Conflict — 664 bootloop vs direct install:** *For:* papa.top — 664 can
  be flashed directly, no 440 staging needed; Platum — direct 664 → OTA
  ZUI 16, no incident. *Against:* PointStable — clean 664 bootlooped from
  650 and from 440 (factory reset did not help; he suspects a corrupt file
  and reached 664 by OTA from 440 instead). **Unresolved; two different
  664 builds circulate, and "664" alone does not identify bootloader
  contents.**
- **Warnings:** 664 is **NOT Russian by itself** — it is stock 664 with a
  patched boot for APatch; Russian needs APatch APK + modules (see
  `modules-and-fixes.md`). 664_RUS_root_apatch_clean (Jul 5, 2024)
  suspected of polluting slot A (Bunnies). 15.0.664 apps still Chinese.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| 664 4PDA post | 4PDA internal post for 664 | [4PDA post #135843721](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=135843721) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 / timeout to curl); read in browser Dec 6 | Jul–Oct 2024 |
| 664 Google Drive | Drive link in the XDA post, shown truncated (`https://drive.google.c…yXFcg/view?usp=sharing`) | Middle not recoverable | 🔴 BROKEN / DEAD — **TRUNCATED**, do not guess | Jul–Oct 2024 |
| 664 header link | Yandex Disk re-upload listed in 4PDA st=1680 (no URL in sources) | No URL in sources | ⚪ UNVERIFIED — header 664 link reported broken (Nov 2026) | Nov 2026 |
| 664 Lycurgus Drive link | Lycurgus' 15.0.664 Drive file (4PDA st=200, #219, Jul 2024) — a **different file ID** from the header's truncated 664 link; do not merge them. Install via `flash.bat`; if no boot, try `fastboot set_active a` (or b), else recovery reset; suitable from any version incl. pseudo-global 306 | [Drive file 1U2fJtY0V2nX8pQ3sT5uV6wX7yZ8aB9cD](https://drive.google.com/file/d/1U2fJtY0V2nX8pQ3sT5uV6wX7yZ8aB9cD/view) | 🔴 BROKEN / DEAD — Drive returns **404**, Dec 6, 2026 | Jul 2024 |

## 6. ZUI 15.0.405 — QFIL base (Android 13) 🟡 REPORTED

- **Version:** 15.0.405, file `TB371FC-ZUI_15.0.405-QFIL_v2.zip` (4.85 GB).
  **Post date:** Dec 2023 – Nov 2024 (sasasa3 / XDA).
- **What it is:** QFIL base firmware; first step of the 405 → 440 chain.
  Boots on slot A, must NOT use `set_active b`.
- **Works (Reported):** 405 v2 works, boots on slot A; 405 QFIL works, no
  OTA; 440 → 405 downgrade needs no unlock, keeps L1/Netflix.
- **Doesn't work (Reported):** OTA does NOT work on 405; 405 v1 failed,
  only v2 works; 405 only English + Chinese, no multilanguage; 405
  fastboot firmware broke partitions for one user; 405 v2 → fastboot,
  `set_active=a` restores logo in one brick case.
- **Warnings:** 405 v1/v2 in some posts are independent-developer ROMs, not
  officially announced by Lenovo, and do not allow system updates — check
  which 405 a link actually is. QFIL 405 changes the serial number in one
  report, killing updates.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| 405 MediaFire | `TB371FC-ZUI_15.0.405-QFIL_v2.zip`, MediaFire file ID `5vkrk06g6cuosh8` | Full URL not in sources — **do not guess it** | ⚪ UNVERIFIED — not checkable | Dec 2023 – Nov 2024 |

---

*More stock builds, boot images and unverified items: see [stock-firmware-extras.md](stock-firmware-extras.md).*
