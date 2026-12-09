# Custom Android kernels

Last verified: 2026-12-09. Device: Lenovo Xiaoxin Pad Pro 12.7 2023
(TB371FC, Snapdragon 870, bootloader unlocked, Widevine L1 already lost).
Custom kernels for the TB371FC's Android side. Stock kernel is 4.19
(`4.19.157-perf+` / `4.19.198-perf+` in the sources). Kernel work was the
least-verified area in the Dec 6 sweep — that changed Dec 9, 2026, when
the smith-dog tree was read in full and cloned locally.
Cross-checked against `~/workspace/tb371fc-linux-analysis/RESOURCES.md`
and `ANALYSIS.md`.

**Status labels:** ✅ WORKING = author's own device test or multiple
independent confirmations. 🟡 REPORTED = one or more users say it works,
not independently verified. ⚪ UNVERIFIED = claimed, no test evidence, or
reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.
🔧 OUR BUILD = built/read by us, verified on the bench — not yet proven
on the tablet.

> ⚠️ **Safety first:** **Relock is impossible** (command disabled;
> forcing it has hard-bricked a device). **Back up boot/recovery/vbmeta
> and keep a working firmware in the neighbouring slot before any boot
> experiment** — after ~7 failed boots a slot is marked unbootable and
> auto-switches; if the neighbouring slot has no working bootloader chain
> and fastboot is unreachable, only EDL remains. Wrong `abl` = hardest
> brick. `fastboot boot` does NOT work on this tablet; only fastbootd in
> stock recovery flashes a kernel. "Don't flash thoughtlessly"
> (4PDA st=1780).

## 1. smith-dog — custom Android kernel, the ROM starting point (v2.2) 🟡 REPORTED

- **Version:** v2.2 (Nov 2, 2026, build #789), kernel **4.19.325-perf++**.
  Earlier: v2.1 (Sep 27, 2026, build #743), v2.0 (Sep 19, 2026), v1.9–v1.3.
- **Source / author:** smith-dog (4PDA st=1760, st=1780, Sep–Oct 2026;
  GitHub repo read in full Dec 9, 2026). Repo:
  [smith-dog/kernel-tb371fc](https://github.com/smith-dog/kernel-tb371fc)
  — GPL-2.0, 15 stars, 6 forks, branches `main` and `dev` (both updated
  Nov 2, 2026). **Cloned locally Dec 9, 2026** (1.4 GB, 66,868 files);
  Makefile confirms 4.19.325; `tb371fc/` configs and scripts present.
- **What it is:** a proper vendor tree, not a Frankenstein of random
  kernels. Base: Lenovo's official GPL source dump for the tablet
  (via `lss4/android_kernel_lenovo_paladin`). Linux-stable merged
  4.19.157 → 4.19.325 (168 stable releases) into the Lenovo vendor tree.
  Bring-up patch series p1–p371 in `tb371fc/scripts/`. From v1.5,
  Wi-Fi/audio/acceleration drivers are built into the kernel image.
  KernelSU (backslashxx fork v3.3.1+) runs as a loadable kernel module,
  decoupled from the image. v2.2 aligned the TFA9894 speaker-amp cluster
  to stock and claims bootloop/keyboard fixes. Build: WSL2 Ubuntu,
  clang 21.1.8, config `tb371fc/config-v2.0.txt` as `.config`.
  The 2022-generation qcacld Wi-Fi sources are not in git (too large) —
  fetched externally via `tb371fc/scripts/p224-build.sh`. Lenovo never
  published the 144 Hz display driver, so that stays in stock form.
  **Device codename is `paladin`** (defconfigs `paladin_*`, GPL dump via
  `lss4/android_kernel_lenovo_paladin`). No TB371FC device tree in the
  repo — the vendor DTS is an external symlink (404); see §8.
- **Claims working (repo README, v2.2):** 4× TFA9894 speakers (amp
  firmware built in), camera video recording, Venus hardware decode,
  charging protection (40–60% hold, battery-care switch), fingerprint
  power-rail fix, Wi-Fi/Bluetooth, double-tap-to-wake, USB-C OTG host,
  VINTF compatibility, deep suspend, Docker iptables support. Wi-Fi
  connects within ~15 s after flashing; speakers, recording, touch and
  144 Hz claimed to work out of the box.
- **Open issues (GitHub, read Dec 9, 2026):** #1 charging readback
  (SMB1398, opened Nov 26, 2026 — still open despite v2.2 notes claiming
  a fix); #2 USB device mode never attaches (opened Dec 3, 2026); #4
  audio distortion in VoIP calls after the TFA9894 alignment (opened
  Dec 5, 2026 — despite v2.2 claiming the VoIP regression passed).
  Issue #3 disputes the README calling the TB371FC a 2021 model (it is
  a 2023 model). **Brightness, sensors and pen status are not stated
  in the README.**
- **Verdict (Dec 9, 2026): the best Android kernel candidate found and
  the acceptable starting point for a device-specific ROM** — but it is
  NOT yet validated on the tablet. Validate first by flashing the v2.2
  boot image and testing speakers, refresh, pen, battery, suspend,
  brightness, sensors and USB before committing to a ROM build.
- **Warnings:** "Don't flash thoughtlessly" (4PDA st=1780). KernelSU
  manager APK must match the fork. 4PDA st=1760/1780 were Cloudflare-blocked
  to the cloud browser and read via device browser Dec 6, 2026.
- **Date seen:** Oct–Nov 2026; repo read in full Dec 9, 2026.

## 2. tem423 / tem4230 — Android kernel 🔴 BROKEN / DEAD

- **Version:** `android_kernel_lenovo_tb371fc`, 4.19.325-perf++.
- **Source / author:** tem423 / tem4230 (XDA + 4PDA). Repo:
  [tem423/android_kernel_lenovo_tb371fc](https://github.com/tem423/android_kernel_lenovo_tb371fc)
  — **ARCHIVED / read-only since Nov 29, 2026. The author disowns it:**
  all branches described as poor quality; brightness unadjustable,
  sensors/audio broken, shutdown charging broken, refresh rate locked
  at 120, media playback at 0.5× speed.
- **What it is:** a Frankenstein build — touch driver from ila-embsys,
  ktz8866ab driver from TB321FU, battery/hardware drivers from TB360ZU
  and TB370FU, battery code from Xiaomi sm8250 sources; based on a
  TB-Q706F kernel with a Xiaomi sm8250 baseline. No TB371FC device tree
  in the repo (vendor DT path external, 404); no tb371fc defconfig (uses
  kona/paladin configs). GitHub Actions compile runs succeeded (last
  Oct 6, 2026, ~20 min) — **compiling is not working**. One release
  ("boot", Jun 8, 2026) holds a 96 MB `boot.img` that appears to be an
  original boot image, not a new kernel. The author recommends
  smith-dog/kernel-tb371fc as more complete.
- **Earlier conflict (now resolved):** "commits appear to fix
  everything" (4PDA st=1680 — reporter's impression, not a test) vs the
  compiled kernel **cannot power on** (XDA p.66, ila-embsys commit
  7709a49 build attempt); display-off shutdown, abnormal battery,
  backlight not returning — workaround commit `9bc935d` keeps backlight
  always on; **audio issue still unresolved** (XDA p.70). tem423's
  "originalboot" boots (4.19.157-perf+) — but -Ila- found its GPU OPP
  table changed, so it is NOT plain stock. The archive and the author's
  own verdict settle it: **do not use this kernel**.
- **Date seen:** May–Jun 2026; repo read Dec 9, 2026.

## 3. ila-embsys — desktop-Linux kernel, NOT an Android kernel 🔴 BROKEN / DEAD (Android track)

- **Version:** commit `7709a49f` (cited in 4PDA st=1460 and XDA p.63)
  for the Android attempt. The repo itself is now a **mainline desktop
  Linux 6.12.30** tree for the TB371FC (see below).
- **Source / author:** ila-embsys (GitHub). Repo:
  [ila-embsys/linux-android-msm-lenovo-p12](https://github.com/ila-embsys/linux-android-msm-lenovo-p12)
  — live (200), 4 stars, 3 forks, default branch
  `tb371fc-desktop-linux-6.12`, updated Dec 5, 2026.
- **What it is now:** "Linux kernel source tree with patches to run
  regular desktop Linux on Lenovo TB371FC" — forked from
  torvalds/linux. Device tree `sm8250-lenovo-tb371fc.dts` and defconfigs
  `vendor/tb371fc_defconfig` / `vendor/gki_tb371fc_defconfig` are
  present. No releases. This is the **Linux route** (see `linux.md`),
  not an Android ROM kernel.
- **The Android attempt (dead):** kernel sources with
  `tb371fc_defconfig`; compilation succeeds (GitHub Actions action.yml
  completes); **booting does not** — the compiled kernel cannot power on
  (XDA p.66–67). Modified tb-q706f kernel "cannot power on" / cannot
  enter Android when packed into original boot.img; hardware differs
  from tb-q706f beyond display, extent unknown; Clang mismatch suspected
  (tb-q706f source includes Android 10-era clang-r353983c).
- **Date seen:** Oct 2025 – May 2026 (Android attempt); repo re-read
  Dec 9, 2026 (now desktop Linux 6.12.30).

## 4. cloudsweets — kernel / device-tree / EDK2 repos (uncompiled) 🔴 BROKEN / DEAD

- **Version:** no version in sources.
- **Source / author:** cloudsweets (GitHub, cited in 4PDA st=1300,
  Oct 2025). Also cited: `android_device_lenovo_TB371FC` and
  `android_bootable_bootloader_edk2_tbay` (same author, no URLs in sources).
- **What it is:** kernel, device-tree and EDK2 bootloader repos for the
  TB371FC. **Uncompiled / unproven** (reported, Oct 2025).
- **Link check Dec 6, 2026:** the kernel repo URL returns **404** —
  repo gone or made private. Marked dead; the other two repos were never
  given URLs in the sources.
- **Date seen:** Oct 2025; read Dec 6, 2026.

## 5. kotC9 — custom kernel from Q706F sources (earliest in the topic) 🟡 REPORTED

- **Version:** no version number; boot.img packing script for 664.
- **Source / author:** kotC9 (4PDA st=200, #202, #206, Jul 2024).
  Repo: [kotC9/tb371fc_kernel](https://github.com/kotC9/tb371fc_kernel)
  — HEAD 200, Dec 6, 2026.
- **What it is:** Q706F kernel sources rebuilt with a TB371FC config;
  boots 664 Android. The earliest custom-kernel source in the topic;
  connects to kotC9's later postmarketOS attempt (4PDA st=1220 — stops
  at ramdisk, gave up).
- **Works (reported):** display, charging, adb shell, power/volume
  buttons work.
- **Doesn't work (reported):** touchscreen initially not; display stops
  redrawing after a button press; AVC-denied SELinux errors. Author:
  "a lot of things don't work, far from final".
- **Date seen:** Jul 2024; read Dec 6, 2026.

## 6. Patched KernelSU custom kernel (4PDA header, misc) ⚪ UNVERIFIED

- **Version:** "Patched KSU custom kernel" — no version in sources.
- **Source:** 4PDA topic header (Misc section), current as of Nov 2, 2026.
- **What it is:** listed in the 4PDA header as a resource. No link and no
  test reports in the saved sources. Read Dec 6, 2026.

## 7. Kernel build notes (from the sources)

- Kernel build needs Linux, 16+ GB RAM, 8+ cores, **Python 2.7**
  (4PDA st=1480). Python 2.7 issue bypassed by `CC = $(REAL_CC)` instead
  of `gcc-wrapper.py` (4PDA st=1500).
- Toolchains from the Lenovo TB-Q706F archive `s410005_220715_row` — **NOT
  TB371FC-specific, verify model** (4PDA st=1500).
- TB-Q706F is the Tab P12 Pro, a different model, repeatedly conflated
  with the TB371FC.
- Bunnies is adapting DTS for 6.12; -Ila- says adapting the stock tree is
  "utopia" — realistic paths are 4.19 + original DTB/DTBO or a similar
  board's DTB (4PDA st=1700).
- Kernel 4.19 is called "bad" (зашквар) by Bunnies, compared with Realme
  Android 14 devices on kernel 6.1; kernel/efficiency affects autonomy,
  smoothness and speed (4PDA st=320).
- Konabess GPU undervolt works; OC cap 683 MHz (XDA p.63).
- **Custom kernel is unlikely** — "build devicetree yourself only,
  existing devicetree unstable/unusable" (4PDA st=1740).
- postmarketOS + vendor kernel stops at the ramdisk — kotC9 tried and
  gave up (4PDA st=1220, Jul 2025).
- Related: the desktop-Linux 6.12 kernel in
  [oproskyrin/TB371FC-6.12](https://github.com/oproskyrin/TB371FC-6.12)
  is a different track (Linux desktop, not Android) — see `linux.md` §1.

## 8. Device tree — the other half of a ROM (Dec 9, 2026) 🔧 OUR BUILD

A kernel alone does not make a ROM. A device-specific Lineage ROM also
needs a device tree, vendor blobs, and a build machine.

- **Device tree skeleton built Dec 9, 2026** (6 files, 775 lines):
  `BoardConfig.mk`, `device.mk`, `lineage_paladin.mk`,
  `AndroidProducts.mk`, `README.md`, `vendor/lenovo/paladin/proprietary-files.txt`
  (template only). Hardware extracted from the stock `boot_a.img` DTB
  (3 concatenated kona DTBs; v2.1 is the one for this SoC) and the
  `dtbo_a.img` overlays (14 entries, decompiled).
- **Hardware confirmed from the DTB/DTBO:** panel **NT36532** (BOE and
  Tianma variants), 2944×1840, DFPS 30/60/120/144; Novatek touch with
  pen-support; NXP CTN730 pen (I2C 0x28); KTZ8866A/B backlight; QCA6390
  Wi-Fi/BT; SMB1398 charger + 10200 mAh battery; Goodix fingerprint;
  FSA4480 USB; Qualcomm SSC sensors; hall sensor; folio keyboard MCU.
- **Discrepancy:** the DT describes 4× WSA881x speakers (generic
  Qualcomm reference) — that does **not** match the real 4× TFA9894
  amps. The TFA9894 wiring is not in the DT.
- **NOT buildable yet:** vendor blobs missing (no `vendor.img` in the
  backups); super size + dynamic partitions unmeasured; vendor device
  tree missing (not in the kernel repo, no paladin overlay in the stock
  DTBO); fstab / vendor.prop / sepolicy / overlays TODO; a Lineage tree
  needs a 150–250 GB build machine.
- **Download (kernel + device tree bundle):** the smith-dog kernel tree
  (4.19.325, 1.4 GB) + the device-tree skeleton (6 files) + README in
  one compressed archive — `TB371FC-kernel-and-device-tree-20261209.tar.xz`,
  344,511,760 bytes, SHA-256 `9b348b69…0113c9`:
  [Drive file](https://drive.google.com/file/d/16Gay8D7zAAL7_RVBObf8Dvvp09vn_--v/view?usp=drivesdk)
  (our file, shared by link, Dec 9, 2026).
- **Build-machine note (Dec 9, 2026):** a shallow repo sync + minimal
  manifest can shrink a Lineage source tree to roughly 40–60 GB by
  pulling only the repos this device needs from LineageOS GitHub — but
  build output is still 30–60 GB, so a full ROM build on the current
  87 GB-free VM is borderline. This route is being considered, not done.

## Link table

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| smith-dog kernel | Best Android kernel candidate; v2.2, 4.19.325, GPL dump + p1–p371 (§1) | [smith-dog/kernel-tb371fc](https://github.com/smith-dog/kernel-tb371fc) | ✅ live (200) — repo exists; kernel itself NOT yet validated on the tablet (§1) | Dec 9, 2026 |
| tem423 kernel | Archived, author disowns it, broken subsystems (§2) | [tem423/android_kernel_lenovo_tb371fc](https://github.com/tem423/android_kernel_lenovo_tb371fc) | ✅ live (200) — repo exists but is **archived Nov 29, 2026; do not use** (§2) | Dec 9, 2026 |
| ila-embsys kernel sources | Now mainline desktop-Linux 6.12.30 tree; Android attempt does not boot (§3) | [ila-embsys/linux-android-msm-lenovo-p12](https://github.com/ila-embsys/linux-android-msm-lenovo-p12) | ✅ live (200) — repo exists; Android kernel does not boot (§3) | Dec 9, 2026 |
| cloudsweets kernel repo | Kernel repo, commit 2b37a5eac4ceeaefc5fba7f6de8d8fbf54d9f8a6 (§4) | `cloudsweets/TB371FC_KERNEL` — URL removed, repo gone | 🔴 DEAD — 404 (Dec 6, 2026) | Dec 6, 2026 |
| kotC9 kernel | Earliest custom-kernel source in the topic; boots 664, partial function (§5) | [kotC9/tb371fc_kernel](https://github.com/kotC9/tb371fc_kernel) | ✅ live (200) — repo exists; kernel itself is partial, "far from final" (§5) | Dec 6, 2026 |

**Not verified / not in sources:** no full URLs exist for cloudsweets'
device-tree / EDK2 repos. The tem423 "fixes everything" impression (§2)
is contradicted by the cannot-power-on build reports and the author's own
archived verdict — left as an explicit conflict, not smoothed over.
