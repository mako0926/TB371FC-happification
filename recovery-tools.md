# Recovery, flashing & backup tools

Everything needed to recover, unlock, back up and re-flash the TB371FC.
**Read the safety section in README.md first** — several of these tools can
brick the tablet if misused.

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

---

## 1. TWRP 3.7.1 for TB371FC

- **Version:** TWRP 3.7.1 (multiple builds: landscape, portrait, 43.3 MB /
  43.27 MB / 72.1 MB)
- **Source / author:** Bunnies ("Fully working TWRP 3.7.1", 4PDA st=780);
  re-uploaded by Note4_unlock (XDA p.50); portrait build by Bandroid-305
  (XDA p.65, 72.1 MB).
- **Link:** `twrp_3.7.1.img.zip` attached in 4PDA post (dl/post/31759185 —
  4PDA attachment ID, no direct URL in sources) and XDA #45 (43.3 MB).
  4PDA header: TWRP 3.7.1 →
  https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=128504307
  (post ID 128504307, cited in sources).
- **What it is / for:** Custom recovery; install
  `fastboot flash boot twrp.img` then `fastboot reboot recovery` (on
  global ROM), or `fastboot flash recovery twrp_3.7.1.img` (4PDA method).
  Works independent of system firmware (per Bunnies).
- **Works (Reported):** Fully working per Bunnies; re-upload fixed
  SD-card mounting (Oct 24, 2024); RW conversion + GApps flash reported
  working; TWRP is slot-independent / separate recovery partition (per
  Note4_unlock); can flash vanilla GSIs + GApps; portrait build claims
  decryption / touch / battery / USB / ADB / bootloop / flicker / FastbootD
  fixes.
- **Doesn't work (Reported):** Landscape-only in the XDA p.50 build, minor
  layout glitch; TWRP display bug — set 60 Hz (4PDA header); initial
  reports: TWRP saw neither microSD nor USB drive, only internal; TWRP
  disputed on 405 (siamese007: "Forget about TWRP, not for your version");
  TWRP doesn't always work well — DSU recommended instead for GSI tests;
  one user: entering recovery went to fastboot and stayed there, only
  power-off / QFIL mode, no fix; TWRP data restore 474 → global hung
  (recovered from 664); speaker-fix file cannot be installed in TWRP for
  some users; FastbootD via TWRP `.bat` does not launch (use PC commands).
- **Warnings:** Boot.img can be flashed from TWRP recovery and backups
  work (4PDA st=1760). Only fastbootd in **stock** recovery flashes the
  kernel. Prerequisites: bootloader unlock + USB debugging; flashing
  ~10 min; after flash the system is all Chinese, English option at setup.
- **Date seen:** Oct 2024 – Feb 2026.

## 2. QFIL / QPST + EDL recovery (the rescue path)

- **Version:** QFIL 2.0.3.5 (QPST-bundled QFIL, not standalone);
  QPST_2.7.496; Qualcomm USB Driver v1.0.10061.1; LenovoUsbDriver_v1.1.34
- **Source / author:** papa.top EDL post #744 (Oct 14, 2024, edited Mar 3,
  2026); Ledesma90 QFIL tutorial (XDA p.8/p.14).
- **Link:** 4PDA EDL post:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=132833751
  (post ID 132833751, cited in sources). Corrected QFIL/QFILHelper
  flash/restore/backup instruction:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=133579721
  (post ID 133579721, cited in sources).
- **What it is / for:** Emergency Download mode flashing via Qualcomm
  Firehose — the last-resort recovery when fastboot is gone. **Order
  matters (papa.top):** (1) start/configure QFIL 2.0.3.5 first, Flat Build,
  programmer `prog_firehose_ddr.elf`, search path `C:\len440\images`,
  rawprogram/patch files; (2) disable driver signature enforcement
  (Windows Recovery, option 7); (3) only then install the Qualcomm driver
  (choose **ETHERNET-DHCP, not WWAN-DHCP**) and connect the tablet last.
  Driver zip in the post (18.35 MB).
- **Works (Reported):** Proven brick recovery with 440 (see
  `stock-firmware.md`); EDL entry: hold Vol Up 6 s+ + connect cable for
  9008; EDL test points near the battery connector — must stay shorted
  for the **entire** flash (one user soldered wires); screen is
  adhesive-mounted (hair dryer + suction cups to disassemble).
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
- **Warnings:** **Never check "Erase All Before Download" in QFIL**
  (bootloop). QFIL 440 wipes/factory-resets. EDL entry by connecting the
  two most-left of 6 board points (reported once). If primary bootloaders
  are corrupted, "even I don't know" (lddnsk). Do NOT reboot if abl/xbl
  flashing errored — high probability of full hard brick.
- **Date seen:** Oct 2024 – Jun 2026.

## 3. Bootloader unlock — sn.img method

- **Version:** Lenovo unlock portal `m.zui.com/iunlock`
- **Source / author:** Lenovo; XDA (sasasa3, Ledesma90, aradai).
- **Link:** Unlock site: `m.zui.com/iunlock` (given verbatim in sources).
  No direct link to the portal in the saved sources beyond the domain.
- **What it is / for:** Request an `sn.img` unlock file from Lenovo,
  flash it to unlock the bootloader. WinHex method (XDA p.5): replace
  `AAAAAAAA` in the file with your own serial number; commands
  `fastboot flash unlock sn.img` / `fastboot oem unlock-go` /
  `fastboot flashing unlock`. **MUST modify with your own SN — do NOT
  flash unmodified.**
- **Works (Reported):** Unlock works with the correct SN (from the
  bootloader screen, NOT the box number); charge >50% first; one working
  fix: `HAHAHAHA` → fastboot SN (e.g. `211ebd68`).
- **Doesn't work (Reported):** Unlock site: Lenovo account needed,
  huge-font broken layout, daily quota ("come again tomorrow"), submit at
  00:01 Beijing time, **avoid Gmail** (Hotmail worked); IMEI is for phones
  only, not tablets; `sn.img` flash failed "Download is not allowed on
  locked devices" (yuito); repeated failures for aradai despite correct
  folder/command (suspected sn.img file or old ADB/fastboot); `fastboot
  flash unlock sn.img` and `flash abl_a` both FAILED "unknown command"
  after a mixed 440/154 flash (Palich. — serial changed); `fastboot oem
  unlock` FAILED "unknown command" in one case.
- **Warnings:** Unlocking wipes Android data. **Unlock is irreversible**
  (see README). QFIL FRP method: change `frp` last byte 0→1 if OEM unlock
  is not enabled; firmware cannot be flashed via QFIL until the bootloader
  is unlocked.
- **Date seen:** Dec 2023 – Jan 2026.

## 4. Partition backup (QFIL Partition Manager) — DO THIS FIRST

- **Version:** QFIL Partition Manager procedure (Bunnies, 4PDA st=360, #379)
- **Source / author:** Bunnies; video walkthrough:
  https://www.youtube.com/watch?v=FBfQLYEVldA (given verbatim).
- **What it is / for:** Back up your own stock partitions so you can
  restore after failed experiments. Steps: (1) put the tablet in EDL
  mode; (2) download the 440 EDL firmware — the firmware itself isn't
  needed, but its archive contains `firehose_ddr.elf`; (3) download QFIL;
  (4) select `firehose_ddr.elf` from the 440 archive; (5) open Partition
  Manager in the top menu; (6) back up the needed partitions — mainly
  **super, boot, recovery, data**.
- **Works (Reported):** QFIL backup/restore: load each `.bin` one by one
  into the partition of the same name; partitions #1–41 take seconds, #42
  (`super`) takes minutes — let it finish (siamese007, Global ROM backup
  Drive file ID `1dOv7Blf8K2a4S3PR_xkCLyN9r90aEPmp`).
- **Doesn't work (Reported):** Full partition backup restore via QFIL did
  NOT work for one user; QFIL backup of a Global ROM failed due to a
  partition-table mismatch; whether the 440-EDL backup method applies on
  latest ZUI 16 — unanswered.
- **Warnings:** **Marko has no pre-unlock EDL/persist backup.** The
  author's Linux-port method was an EDL readback (44 regions, 632 MB)
  using the stock Firehose programmer; ordinary `fastboot fetch` does not
  work on this tablet. Back up `lk_a/lk_b`, `boot_a`, `vbmeta_a` and
  TWRP-backup to SD even before rooting (XDA p.70 advice).
- **Date seen:** Sep 2024.

## 5. Fastboot / ADB tooling

- **Version:** Android platform-tools v37.0.3 (installed at
  `~/workspace/android/platform-tools` on Marko's machine, Dec 6, 2026);
  Minimal ADB Fastboot v1.4.3.exe (1 MB, drag-and-drop boot.img flashing tip)
- **Source / author:** Google (platform-tools); fawazahmed0 (installer).
- **Link:** ADB/fastboot installer:
  https://github.com/fawazahmed0/Latest-adb-fastboot-installer-for-windows?tab=readme-ov-file
  (given verbatim in the 4PDA header). ADB driver: `adb.clockworkmod.com`
  (cited in sources — verify before use).
- **What it is / for:** `adb` / `fastboot` for flashing, unlocking,
  debugging. Useful commands from the sources: `adb shell -c getprop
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
- **Date seen:** 2024–2026.

## 6. FRP erase (before reset / firmware switch)

- **Version:** QFIL Partition Manager → `frp` → Manage Partition Data →
  erase.
- **Source / author:** 4PDA st=1720.
- **What it is / for:** Erase Factory Reset Protection before resetting
  or switching firmwares; always sign out of Google before a reset /
  firmware switch. Stuck FRP blamed for many problems.
- **Date seen:** Jun–Jul 2026.

## 7. Drivers

| Driver | Notes | Status |
|---|---|---|
| Lenovo driver (RSA) | In 4PDA header "Drivers and utilities"; LenovoUsbDriver_v1.1.34. | Reported |
| Qualcomm USB Driver v1.0.10061.1 | 18.35 MB zip in papa.top's EDL post; install ETHERNET-DHCP, not WWAN-DHCP. | Reported |
| Qualcomm QDLoader 9008 | `xiaomifirmware.com` cited in XDA p.34 — verify before use. | Unverified |
| "Android Sooner Single ADB Interface" | Worked for whistlerw when Lenovo + RSA drivers showed exclamation marks. | Reported |
| Realme Q3s thread driver | Cited as the QFIL Sahara-fail fix driver (4PDA topic 1050605, post #116999030) — Windows asks permission ~5 times. | Reported |
