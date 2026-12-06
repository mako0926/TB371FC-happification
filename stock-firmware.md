# Stock firmware (official Lenovo ZUI)

Official Lenovo ZUI builds for the TB371FC. These are Chinese (CN) firmwares;
there is **no original Lenovo global ROM** for this tablet — anything called
"global" is a port (see `global-ports.md`).

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

## The OTA / upgrade chain (as reported)

The repeatedly cited working chain is:

```
15.0.405 (QFIL) → 15.0.440 (fastboot .bat) → OTA 490 → 650 → 16.0.430 → 16.0.443 → 16.0.474
```

- 440 flashes to slot B — `fastboot set_active b` fixes the resulting
  bootloop; 405 boots on slot A and must NOT use `set_active b`.
- 440 → 405 downgrade needs **no** unlock and keeps L1/Netflix (Reported).
- 490 → 440/405 downgrade **does** need unlock, which is irreversible and
  kills HD streaming/banking (Reported).
- OTA does NOT work on 405. OTA works from 440.
- Do NOT use OTA updates with an unlocked bootloader (Reported warning).
- Manual OTA 430 → 443: rename the OTA zip to `OTA.zip` in internal-storage
  root, Settings → About tablet → System update, tap the version number
  7 times to reveal the hidden 4th "Install Update Package" option
  (Reported, Lycurgus / Jaeger Uras).

---

## 1. ZUI 16.0.474 — latest stock (Android 14)

- **Version:** 16.0.474
- **Source / author:** Lenovo official; 4PDA header (post #1528, st=1520);
  XDA sharing thread.
- **Link:** Lenovo CDN package `TB371_ZUI_16.0.474_Tool.7z` — no direct URL
  in the saved sources; 4PDA header points to post #1528. A temporary
  Yandex re-upload was posted: https://disk.yandex.ru/d/-5yHs6tu8zAJBg
  (Reported, Nov 2025 — temporary, may be dead).
- **What it is / for:** Latest official stock firmware; the daily-driver
  baseline and the firmware the Linux 6.12 port's firmware docs target.
- **Works (Reported):** Very stable; smoother than 16.0.443; SetEdit language
  works; Dolby Atmos works on stock; OTA bootloop once reported, fixed by
  format + re-update. Downgrade 16.0.474 → 16.0.430 fixed a screen freeze for
  one user (3 days, "wonderfully", more fluid).
- **Doesn't work / bugs (Reported):** Touchscreen freezes (power button
  twice / screen off-on temporarily fixes; workaround: clean install +
  disable auto refresh, set 60 Hz — 120 Hz problem returns); rare home-screen
  touch freezes (reboot helps); ZUI Home lag (disable "Allow window-level
  blurs"); status-bar does not disappear in some apps' fullscreen mode;
  Netflix stuck at logo despite Strong Integrity (clear/reinstall/downgrade
  failed, unresolved); TTS/screen reader broken on stock 16.0.474 (works on
  Android 16 GSI DSU); update left one user stuck on ZUI logo >3 h.
- **Widevine:** L1 intact on **locked** CN devices (Reported). On unlocked
  devices L3. After debloat/SetEdit, still L3 (Reported).
- **Warnings:** No further updates offered after 474 (Reported). Firmware
  erases everything including TWRP. The 474 build **lacks `super_empty.img`**
  (present in 473) — matters when flashing ported firmwares over it.
- **Date seen:** Dec 6, 2026 (header edited Nov 2, 2026).

## 2. ZUI 16.0.443 — the L1 lead (Android 14)

- **Version:** 16.0.443
- **Source / author:** Lenovo official OTA; Jaeger Uras manual-OTA walkthrough.
- **Link:** Manual OTA zip, Google Drive file ID `11giwT01xmTdQ7qqI_mzhKLPBKUT4ECpT`
  (full URL not exposed in the saved sources — **do not guess it**). A second
  Drive link `16sD9uFDf-aQg05cvfbhFUqRmeUR_SU-x` was posted for the 430→443
  manual OTA (same caveat).
- **What it is / for:** Manual OTA update from 16.0.430; the only unverified
  lead for restoring Widevine L1.
- **Works (Reported):** Fixes the L3 issue and home-screen/app-drawer stutter
  for many users; full-HD Netflix restored for some (via SpeedCN VPN Trial
  VIP Line in some reports); "super fluid", Wi-Fi/BT work.
- **Doesn't work / conflicting (Reported):** Others stayed L3 after updating
  until cache clear + Netflix reinstall; one user Netflix still L3 after
  update. Dolby Atmos cannot be turned off (toggle stays on). Battery icon
  disappears after the SetEdit language method.
- **Warnings:** Install via the hidden 4th "Install Update Package" option.
  SpeedCN VPN route failed for some users.
- **Date seen:** Nov 2024 (XDA pp.51–56).

## 3. ZUI 16.0.430 — full OTA (Android 14)

- **Version:** 16.0.430
- **Source / author:** Lenovo official; posted by Platum / Lycurgus.
- **Link:** https://ota-cdn.lenovo.com/firmware/2024828185240998-6800.zip
  (full OTA zip, given verbatim in multiple sources). Also as QFIL v2 on
  MediaFire (no URL in sources — file ID not given).
- **What it is / for:** Full system-image OTA to Android 14; installable from
  any original firmware version per Lycurgus (rename to `OTA.zip`, hidden
  install-from-archive option — see chain above).
- **Works (Reported):** Clean 664 with unlocked bootloader accepted the OTA
  to 430; Prime Video HD after 430; "everything works well".
- **Doesn't work / bugs (Reported):** Settings app fails to open after
  flashing for some users (fix: delete new video drivers in Magisk, or delete
  a custom `ZuiSettings.apk`); Netflix Widevine dropped L1 → L3 after 430
  on locked tablets for several users (factory reset + cache clear did NOT
  fix); dirty install had freezes + russification problems (clean reinstall
  fixed); Battery Protection / bypass-charging failed in-game (60% → 0 in
  ~1.5 h, no low-battery warning); WhatsApp video-call volume slider no
  longer lowers call volume; "Settings keeps stopping" loop after
  auto-update to Android 14 (fix: recovery wipe data).
- **Warnings:** Rollback 430 → 664 OTA bootloops; only rollback to 15.0.442
  worked for one user. 430 payload ~4.5 GB, ~1 h+ via FastbootEnhance,
  requires 15.0.650 first or bootloop (Reported).
- **Date seen:** Sep–Oct 2024.

## 4. ZUI 15.0.440 — THE rescue firmware (Android 13)

- **Version:** 15.0.440, file `TB371FC-ZUI_15.0.440_FASTBOOT_QFIL_v2.zip`
- **Source / author:** Lenovo official; papa.top post #1591 (Mar 3, 2026);
  XDA sasasa3 / mkwapis110.
- **Link:** MediaFire file ID `k7pjpl2841rb8gl` (full URL not in the saved
  sources — **do not guess it**). 4PDA post:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=142253789
  (post ID 142253789, cited in sources; verify before use).
- **What it is / for:** **Brick-recovery firmware, not a normal-use ROM.**
  papa.top installed it repeatedly via testpoint after bricking his tablet.
  The known-good base to flash first, then OTA upward.
- **Works (Reported — Verified as a recovery path by repeated use):**
  "100% tested/verified" (AllexBast); "always rescues after unsuccessful
  manipulations" (iSailren); 440 via fastboot worked, OTA to latest; QFIL
  install then OTA.
- **Doesn't work / bugs (Reported):** 440 v2 via QFIL alone bootloops for
  some users — must activate slot B (`fastboot set_active b`); 440 v2
  bootlooped a brand-new tablet for one user while 405 worked; laggy/stuttery
  animations, Widevine still L1 but some apps did not fill screen; battery
  drains fast, poor performance (one report).
- **Warnings:** QFIL install **WIPES / factory-resets** — back up first.
  Never check "Erase All Before Download" in QFIL. Flashes to slot B.
  440's archive supplies `firehose_ddr.elf` used for QFIL partition backups.
- **Date seen:** Nov 2024 – Mar 2026.

## 5. ZUI 15.0.664 — last Android 13 (full build string known)

- **Version:** 15.0.664 — `TB371FC_CN_OPEN_USER_Q00028.1_T_ZUI_15.0.664_ST_240414`
- **Source / author:** Lenovo official; V L A D S. (XDA), 4PDA header.
- **Link:** 4PDA internal post:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=135843721
  (post ID 135843721, cited in sources). Google Drive link in the XDA post
  was shown truncated (`https://drive.google.c…yXFcg/view?usp=sharing`) —
  **link truncated, middle not recoverable**. Yandex Disk re-upload listed
  in 4PDA st=1680 (no URL in sources). Header 664 link reported broken
  (Nov 2026).
- **What it is / for:** Last original Android 13 build; "current replacement
  for 440 with working OTA updates", suitable from pseudo-global 306.
  Install: boot to bootloader, unpack archive, run `flash.bat`; if it does
  not boot, switch slot (`fastboot set_active a/b`).
- **Works (Reported):** Direct install then OTA to ZUI 16 without incident
  (Platum); "664" presented as the stable rollback build that OTAs to 430
  (papa.top); many users roll back to 664, newer builds called "raw"/buggy.
- **Doesn't work / conflicting (Reported):** Clean 664 bootlooped from 650
  for PointStable (factory reset did not help; he suspects a corrupt file
  and reached 664 by OTA from 440 instead); 664 immediately bootloops from
  440 for PointStable in another report; 664 is **NOT Russian by itself** —
  it is stock 664 with a patched boot for APatch; Russian needs APatch APK +
  modules (see `modules-and-fixes.md`); 664 can be flashed directly, no 440
  staging needed (papa.top) — disputed by the bootloop reports.
- **Warnings:** Two different 664 builds circulate; "664" alone does not
  identify bootloader contents. 664_RUS_root_apatch_clean (Jul 5, 2024)
  suspected of polluting slot A (Bunnies). 15.0.664 apps still Chinese.
- **Date seen:** Jul–Oct 2024.

## 6. ZUI 15.0.405 — QFIL base (Android 13)

- **Version:** 15.0.405, file `TB371FC-ZUI_15.0.405-QFIL_v2.zip` (4.85 GB)
- **Source / author:** Lenovo official (QFIL package); sasasa3 (XDA).
- **Link:** MediaFire file ID `5vkrk06g6cuosh8` (full URL not in the saved
  sources — **do not guess it**). A Yandex 8 GB version was used by one user
  (no URL in sources).
- **What it is / for:** QFIL base firmware; first step of the 405 → 440
  chain. Boots on slot A, must NOT use `set_active b`.
- **Works (Reported):** 405 v2 works, boots on slot A; 405 QFIL works, no
  OTA; 440 → 405 downgrade needs no unlock, keeps L1/Netflix.
- **Doesn't work (Reported):** OTA does NOT work on 405; 405 v1 failed,
  only v2 works; 405 only English + Chinese, no multilanguage; 405 fastboot
  firmware broke partitions for one user; 405 v2 → fastboot, `set_active=a`
  restores logo in one brick case.
- **Warnings:** 405 v1/v2 in some posts are independent-developer ROMs, not
  officially announced by Lenovo, and do not allow system updates — check
  which 405 a link actually is. QFIL 405 changes the serial number in one
  report, killing updates.
- **Date seen:** Dec 2023 – Nov 2024.

## 7. Other stock builds mentioned (short references only)

| Build | Notes | Status |
|---|---|---|
| 15.0.306 ("pseudo-global") | Seller-installed modified CN ROM, unlocked; no OTA; Widevine L3; Netflix won't open / SD only; stylus works; UI poorly translated. Starting point for many upgrades. | Reported |
| 15.0.309 | Mentioned in XDA p.50 version list; polipan stuck in fastboot/QFIL after flashing. | Reported |
| 15.0.442 | Only version one user could roll back to from 16.0.430. | Reported |
| 15.0.490 | Language issues; 490 → 405 needs unlock. `boot_b.tgz` for 490 (boot_a caused Wi-Fi issue after Magisk root). | Reported |
| 15.0.543 / 545 / 575 / 573 | Incremental OTAs in the 440 → 490 → 573 → 575 chain; 575 scrolling pauses, 144 Hz drops to 120 Hz; 543 lost Nearby Share/Devices; 575 Magisk-patched boot.img broke Wi-Fi (must match firmware exactly). No download links in sources. | Reported |
| 15.0.644 | Full firmware occupying both slots (Bunnies); "not clean, same kind of memory dump"; only 306 and dsafrrot's dump were full-partition. Best used with original boot/bootloader from Vlad, per Bunnies. Link in 4PDA post p=129064644 (cited, verify before use). | Reported |
| 15.0.650 | OTA step before 430; "greatly improves PC mode with keyboard". No download link in sources. | Reported |
| 15.0.665 | Believed latest at one point, no OTA path from .430 seen. No link. | Unverified |
| 15.0.154 | Early build (lolinet); 154 → 405 needs unlock or bootloop. | Reported |
| ZUI 16.0.474 QPST Tool | `TB371_ZUI_16.0.474_Tool.7z`, SHA-256 `1a60d59d…` (truncated in sources) — last-resort restore, writes complete slot-A boot chain + `super`, not the current working slot B. | Reported |

## Stock boot images (for rooting, version-matched only)

- `stock_474_boot_b.bin` (96 MB) and `magisk_474_boot.img` (96 MB,
  mkwapis110, lightly tested) — no URL in saved sources.
- `ZUI16.0.430.boot.bin.7z` (26.3 MB, EDL, slot A, siamese007) — no URL in
  saved sources.
- Original boot images 543/575/650, 96 MB each — no instructions/checksums
  in sources.
- **Rule (Reported):** a Magisk-patched boot.img must match the exact
  firmware version **and** slot, or Wi-Fi breaks / bootloops follow.
  Patch the original boot **on the tablet itself** via Magisk/APatch —
  externally patched boot may cause constant reboots.
