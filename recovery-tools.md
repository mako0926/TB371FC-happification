# Recovery, flashing & backup tools

Last verified: 2026-12-06. Sources: 4PDA topic 1086877 (read Dec 5–6, 2026),
XDA sharing thread 4642987 (all 71 pages, read Dec 6, 2026), and
`~/workspace/tb371fc-linux-analysis/RESOURCES.md`.

Everything needed to recover, unlock, back up and re-flash the TB371FC.
**Read the safety section in README.md first** — several of these tools can
brick the tablet if misused.

**Status labels:** ✅ WORKING = verified by the author's own device test or
multiple independent confirmations. 🟡 REPORTED = one or more users say it
works, not independently verified. ⚪ UNVERIFIED = claimed, no test evidence,
or reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

## ⚠️ Safety — read first

- **Relock is impossible.** The relock command is disabled; one user who
  forced it hard-bricked and permanently broke the rotation sensor.
- **Unlocking kills Widevine L1 permanently** (unlock state is reportedly
  memorised in the SoC). No ROM or relock restores it.
- **Back up persist / super / boot / recovery FIRST** — before any flash.
  Marko has **no pre-unlock EDL/persist backup**; persist restore is closed.
- **440 is rescue firmware** (see `stock-firmware.md` §4).
- **Wrong `abl` = hardest brick.** Do NOT reboot if an `abl`/`xbl` flash
  errors. If primary bootloaders are corrupted, "even I don't know" (lddnsk).
- Do NOT disable `com.lenovo.ue.device` or `com.zui.safecenter` when
  debloating — doing so loses hardware acceleration.
- **Never check "Erase All Before Download" in QFIL** (bootloop).
- `fastboot boot` does NOT work on this tablet. Do NOT switch A/B slots
  casually — a failed GSI can leave slot B as an apparent paperweight.

---

## 1. TWRP 3.7.1 for TB371FC 🟡 REPORTED

- **Version:** TWRP 3.7.1 (multiple builds: landscape, portrait, 43.3 MB /
  43.27 MB / 72.1 MB). **Post date:** Oct 2024 – Feb 2026.
- **Source / author:** Bunnies ("Fully working TWRP 3.7.1", 4PDA st=780);
  re-uploaded by Note4_unlock (XDA p.50); portrait build by Bandroid-305
  (XDA p.65, 72.1 MB).
- **What it is:** Custom recovery; install `fastboot flash boot twrp.img`
  then `fastboot reboot recovery` (on global ROM), or `fastboot flash
  recovery twrp_3.7.1.img` (4PDA method). Works independent of system
  firmware (per Bunnies).
- **Works (Reported):** Fully working per Bunnies; re-upload fixed
  SD-card mounting (Oct 24, 2024); RW conversion + GApps flash reported
  working; TWRP is slot-independent / separate recovery partition (per
  Note4_unlock); can flash vanilla GSIs + GApps; portrait build claims
  decryption / touch / battery / USB / ADB / bootloop / flicker / FastbootD
  fixes. Boot.img can be flashed from TWRP recovery and backups work
  (4PDA st=1760).
- **Doesn't work (Reported):** Landscape-only in the XDA p.50 build, minor
  layout glitch; TWRP display bug — set 60 Hz (4PDA header); initial
  reports: TWRP saw neither microSD nor USB drive, only internal; TWRP
  disputed on 405 (siamese007: "Forget about TWRP, not for your version");
  TWRP doesn't always work well — DSU recommended instead for GSI tests;
  one user: entering recovery went to fastboot and stayed there, only
  power-off / QFIL mode, no fix; TWRP data restore 474 → global hung
  (recovered from 664); speaker-fix file cannot be installed in TWRP for
  some users; FastbootD via TWRP `.bat` does not launch (use PC commands).
  Only fastbootd in **stock** recovery flashes the kernel.
- **Conflict — does TWRP work at all? (three-sided, unresolved):**
  4PDA st=380 (Sep 2024): TWRP 3.7.1 / TWRP_2.7z "neither works, no image
  in recovery" (8894795). 4PDA st=1180 and st=800 (Oct 2024): Bunnies'
  "Fully working TWRP 3.7.1" (post p=132973312, updated build p=132977891;
  exFAT OTG works, backup attempted — papa.top). All three reports are
  kept; the build changed between them, so version/build matters.
- **Warnings:** Prerequisites: bootloader unlock + USB debugging; flashing
  ~10 min; after flash the system is all Chinese, English option at setup.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| TWRP 3.7.1 post | 4PDA header link to TWRP 3.7.1 | [4PDA post #128504307](https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=128504307) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Oct 2024 – Feb 2026 |
| TWRP "fully working" post | Bunnies, "Fully working TWRP 3.7.1 HERE" (4PDA st=800, #808, edited Feb 7, 2025) | [4PDA post #132973312](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=132973312) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Oct 2024 |
| TWRP updated build | Updated TWRP build link (4PDA st=800, #811; "Всё работает" per AllexBast) | [4PDA post #132977891](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=132977891) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Oct 2024 |
| TWRP attachment | `twrp_3.7.1.img.zip`, 4PDA attachment ID dl/post/31759185; XDA #45 (43.3 MB) | No direct URL in sources | ⚪ UNVERIFIED — not checkable | Oct 2024 |

## 2. QFIL / QPST + EDL recovery (the rescue path) ✅ WORKING

- **Version:** QFIL 2.0.3.5 (QPST-bundled QFIL, not standalone);
  QPST_2.7.496; Qualcomm USB Driver v1.0.10061.1; LenovoUsbDriver_v1.1.34.
  **Post date:** Oct 2024 – Jun 2026 (papa.top EDL post #744, Oct 14, 2024,
  edited Mar 3, 2026; Ledesma90 QFIL tutorial, XDA p.8/p.14).
- **What it is:** Emergency Download mode flashing via Qualcomm Firehose —
  the last-resort recovery when fastboot is gone. **Order matters
  (papa.top):** (1) start/configure QFIL 2.0.3.5 first, Flat Build,
  programmer `prog_firehose_ddr.elf`, search path `C:\len440\images`,
  rawprogram/patch files; (2) disable driver signature enforcement
  (Windows Recovery, option 7); (3) only then install the Qualcomm driver
  (choose **ETHERNET-DHCP, not WWAN-DHCP**) and connect the tablet last.
  Driver zip in the post (18.35 MB).
- **Works (✅ — multiple independent confirmations):** Proven brick
  recovery with 440 (see `stock-firmware.md`); EDL entry: hold Vol Up 6 s+
  + connect cable for 9008; EDL test points near the battery connector —
  must stay shorted for the **entire** flash (one user soldered wires);
  screen is adhesive-mounted (hair dryer + suction cups to disassemble).
- **Doesn't work / pitfalls (Reported):** "Switch to EDL fail / fail to
  find Qdloader port" (only FFBM recognised); Sahara fail — fix: move ROM
  to `C:\` root, ASCII-only short path (no full-width/Zenkaku characters,
  no `&` or spaces, e.g. `C:\xiaoxin`); select **ALL** rawprogram/patch XML
  files including `rawprogram_unsparse0.xml`; UFS device type; run
  everything as administrator; clean machine. QFIL 2.0.3.5 Sahara/FHLoader
  Fail in the Asik16071985 bootloop case — fastboot slot-switch + stock
  restore had already failed. QPST Sahara-timeout fix (4PDA st=1700):
  the `.bat` ran Qsaharaserver then fh_loader immediately while the device
  was still in Sahara mode — fix is a **~15 s timeout between them**,
  then it flashed first try. Use USB 2.0, not 3.0; launch `.bat` normally,
  NOT as administrator (lukin5219). COM port number is irrelevant.
  **Battery-reconnect fix (4PDA st=560, #576, papa.top, Oct 2, 2024):**
  QFIL flashing kept dropping out ("No port available", port changed 6→7)
  — fix that worked was reconnecting the battery after entering EDL:
  voltage sagged through the cable under load, the battery levelled it out.
  **After a QFIL error, reboot the tablet into EDL and restart the
  program** (Bunnies, 4PDA st=600, #609, Oct 2, 2024); change the USB port
  or cable first (#608). A ruined cable alone caused failed flashing
  (biglake, st=600, #617). **QFILHelper: press 4, not 5** (papa.top,
  st=600, #620). **9008 recovery sequence (4PDA st=240, #256, FERGREK,
  Aug 2024):** flash 440 via QFIL (XML partitioning + images) → boot,
  enable USB debugging, power off → fastboot-flash 644 and boot → run
  Bunnies' port START.bat → power off, wipe data, boot. Wipe is mandatory
  after the port (partitioning differs — new lenovocust section, global
  symlinks absent on Chinese).
- **Warnings:** **Never check "Erase All Before Download" in QFIL**
  (bootloop). QFIL 440 wipes/factory-resets. EDL entry by connecting the
  two most-left of 6 board points (reported once). Do NOT reboot if
  abl/xbl flashing errored — high probability of full hard brick.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| EDL post #744 | papa.top's EDL / QFIL post | [4PDA post #132833751](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=132833751) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Oct 14, 2024 – Mar 3, 2026 |
| QFIL corrected instruction | Corrected QFIL/QFILHelper flash/restore/backup instruction | [4PDA post #133579721](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=133579721) | 🟡 REPORTED — HEAD blocked (Cloudflare 403 to curl); read in browser Dec 6 | Oct 2024 |

## 3. Bootloader unlock — sn.img method 🟡 REPORTED

- **Version:** Lenovo unlock portal `m.zui.com/iunlock`.
  **Post date:** Dec 2023 – Jan 2026.
- **What it is:** Request an `sn.img` unlock file from Lenovo, flash it to
  unlock the bootloader. WinHex method (XDA p.5): replace `AAAAAAAA` in
  the file with your own serial number; commands `fastboot flash unlock
  sn.img` / `fastboot oem unlock-go` / `fastboot flashing unlock`.
  **MUST modify with your own SN — do NOT flash unmodified.**
- **Works (Reported):** Unlock works with the correct SN (from the
  bootloader screen, NOT the box number); charge >50% first; one working
  fix: `HAHAHAHA` → fastboot SN (e.g. `211ebd68`).
- **sn.img first (4PDA st=80, #91–93, Jun 2024):** flatchy was stuck on
  "your device is corrupted it cannot be trusted" with the tablet not even
  turning off — recovery was using the `sn.img` file FIRST, then flashing
  the custom. Verify `DEVICE STATE` shows "unlocked" in fastboot before
  flashing (kotC9, st=80, #85) — a user who believed the bootloader was
  unlocked found the field still said "locked".
- **Doesn't work (Reported):** Unlock site: Lenovo account needed,
  huge-font broken layout, daily quota ("come again tomorrow"), submit at
  00:01 Beijing time, **avoid Gmail** (Hotmail worked); IMEI is for phones
  only, not tablets; `sn.img` flash failed "Download is not allowed on
  locked devices" (yuito); repeated failures for aradai despite correct
  folder/command (suspected sn.img file or old ADB/fastboot); `fastboot
  flash unlock sn.img` and `flash abl_a` both FAILED "unknown command"
  after a mixed 440/154 flash (Palich. — serial changed); `fastboot oem
  unlock` FAILED "unknown command" in one case.
- **Warnings:** Unlocking wipes Android data. **Unlock is irreversible.**
  QFIL FRP method: change `frp` last byte 0→1 if OEM unlock is not enabled;
  firmware cannot be flashed via QFIL until the bootloader is unlocked.
- **Link:** Unlock site `m.zui.com/iunlock` (domain only in sources — no
  full URL to check).

## 4. Partition backup (QFIL Partition Manager) — DO THIS FIRST 🟡 REPORTED

- **Version:** QFIL Partition Manager procedure (Bunnies, 4PDA st=360,
  #379). **Post date:** Sep 2024.
- **What it is:** Back up your own stock partitions so you can restore
  after failed experiments. Steps: (1) put the tablet in EDL mode;
  (2) download the 440 EDL firmware — the firmware itself isn't needed,
  but its archive contains `firehose_ddr.elf`; (3) download QFIL;
  (4) select `firehose_ddr.elf` from the 440 archive; (5) open Partition
  Manager in the top menu; (6) back up the needed partitions — mainly
  **super, boot, recovery, data**.
- **Works (Reported):** QFIL backup/restore: load each `.bin` one by one
  into the partition of the same name; partitions #1–41 take seconds, #42
  (`super`) takes minutes — let it finish (siamese007).
- **Doesn't work (Reported):** Full partition backup restore via QFIL did
  NOT work for one user; QFIL backup of a Global ROM failed due to a
  partition-table mismatch; whether the 440-EDL backup method applies on
  latest ZUI 16 — unanswered.
- **Warnings:** **Marko has no pre-unlock EDL/persist backup.** His 17
  partition dumps were made Dec 7, 2026 (boot, dtbo, recovery, persist,
  vbmeta, modem… — on Drive as `backup.zip`, 44,419,345 bytes), but there
  is still no full EDL readback and no `super` / `system` / `vendor`
  backup. The Linux 6.12 port's rollback also depends on these backups — see
  [oproskyrin/TB371FC-6.12](https://github.com/oproskyrin/TB371FC-6.12)
  (link only; no files copied from `~/workspace/tb371fc-linux`). The
  author's method was an EDL readback (44 regions, 632 MB) using the stock
  Firehose programmer; ordinary `fastboot fetch` does not work on this
  tablet. Back up `lk_a/lk_b`, `boot_a`, `vbmeta_a` and TWRP-backup to SD
  even before rooting (XDA p.70 advice).

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| Backup video | Bunnies' QFIL Partition Manager walkthrough | [YouTube](https://www.youtube.com/watch?v=FBfQLYEVldA) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Sep 2024 |
| Global ROM backup | siamese007's Global ROM backup, Drive file ID `1dOv7Blf8K2a4S3PR_xkCLyN9r90aEPmp` | [Drive file](https://drive.google.com/drive/folders/1dOv7Blf8K2a4S3PR_xkCLyN9r90aEPmp) | 🔴 BROKEN / DEAD — Drive returns **404**, Dec 6, 2026 | Sep 2024 |

## 5. Fastboot / ADB tooling ✅ WORKING

- **Version:** Android platform-tools v37.0.3 (installed at
  `~/workspace/android/platform-tools` on Marko's machine, Dec 6, 2026);
  Minimal ADB Fastboot v1.4.3.exe (1 MB, drag-and-drop boot.img flashing tip).
- **What it is:** `adb` / `fastboot` for flashing, unlocking, debugging.
  Useful commands from the sources: `adb shell -c getprop
  ro.product.build.version.incremental` (read installed build);
  `fastboot set_active a/b` (slot switching — **do not use casually**);
  `fastboot flash boot boot.img`; `adb reboot fastboot` (fastbootd).
- **Works / pitfalls (Reported):** ADB "waiting for device" on Win10/11
  with 16.0.474, solved via Windows Device Manager updates; vbmeta error
  fixed by using an older platform-tools version; `adb reboot fastboot`
  went to recovery instead of fastbootD for one user (press left button
  once then again, hold Vol Down for mode list, select with Vol Up);
  **fastboot boot does NOT work on this tablet**; Windows user-account
  name must be in Latin characters (create a second account if not).
  **`.bat` won't launch (4PDA st=1520, #1536–1538, Dec 2025):** put the
  firmware and platform-tools in ONE folder (lddnsk, #1537); if the
  `.bat` still does nothing, add `chcp 65001 > nul` after the `@echo off`
  line (Platum, #1538).
- **Date seen:** 2024–2026.

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| ADB/fastboot installer | fawazahmed0's latest ADB/fastboot installer for Windows | [GitHub](https://github.com/fawazahmed0/Latest-adb-fastboot-installer-for-windows?tab=readme-ov-file) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | 2024–2026 |
| Minimal ADB tool | Minimal ADB and Fastboot tool | [androidmtk.com](https://androidmtk.com/download-minimal-adb-and-fastboot-tool) | 🟡 REPORTED — HEAD 200, Dec 6, 2026 | Jul 2025 |
| ADB driver | `adb.clockworkmod.com` | Cited in sources — verify before use | ⚪ UNVERIFIED — domain only, not checked | Jul 2024 |

## 6. FRP erase (before reset / firmware switch) 🟡 REPORTED

- **Version:** QFIL Partition Manager → `frp` → Manage Partition Data →
  erase. **Post date:** Jun–Jul 2026 (4PDA st=1720).
- **What it is:** Erase Factory Reset Protection before resetting or
  switching firmwares; always sign out of Google before a reset /
  firmware switch. Stuck FRP blamed for many problems.
- **Link:** No link — procedure inside QFIL Partition Manager (see §2).

## 7. Lenovo Software Fix PC app 🔴 BROKEN / DEAD

- **What it is:** Lenovo's official PC app for updating/repairing the
  tablet. **Post date:** Jan 2025 (4PDA st=1120, #1123–1124).
- **Doesn't work:** Does NOT work for this tablet — "device is not
  supported" (engvar1981, Jan 29, 2025, answering Seniour's question about
  updating from pseudo-global firmware). Do not rely on it.
- **Link:** No link in sources.

## 8. Drivers

| Driver | Notes | Status | Date seen |
|---|---|---|---|
| Lenovo driver (RSA) | In 4PDA header "Drivers and utilities"; LenovoUsbDriver_v1.1.34. | 🟡 REPORTED | 2024–2026 |
| Qualcomm USB Driver v1.0.10061.1 | 18.35 MB zip in papa.top's EDL post; install ETHERNET-DHCP, not WWAN-DHCP. | 🟡 REPORTED | Oct 2024 |
| Qualcomm QDLoader 9008 | `xiaomifirmware.com` cited in XDA p.34 — verify before use. | ⚪ UNVERIFIED | Jul 2024 |
| "Android Sooner Single ADB Interface" | Worked for whistlerw when Lenovo + RSA drivers showed exclamation marks. | 🟡 REPORTED | 2024 |
| Realme Q3s thread driver | Cited as the QFIL Sahara-fail fix driver (4PDA topic 1050605, post #116999030) — Windows asks permission ~5 times. | 🟡 REPORTED | Oct 2024 |

## What could NOT be verified

- Whether the 440-EDL backup method applies on latest ZUI 16 (unanswered
  in sources). Whether a full QFIL partition-backup restore works (one
  user: it did NOT). The `adb.clockworkmod.com` and `xiaomifirmware.com`
  driver links (domains only in sources, not checked). The TWRP 4PDA
  attachment (no direct URL in sources).
