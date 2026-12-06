# Custom Android kernels

Last verified: 2026-12-06. Device: Lenovo Xiaoxin Pad Pro 12.7 2023
(TB371FC, Snapdragon 870, bootloader unlocked, Widevine L1 already lost).
Custom kernels for the TB371FC's Android side. Stock kernel is 4.19
(`4.19.157-perf+` / `4.19.198-perf+` in the sources). Kernel work is the
least-verified area in the sweep: several repos exist, few boot.
Cross-checked against `~/workspace/tb371fc-linux-analysis/RESOURCES.md`
and `ANALYSIS.md`.

**Status labels:** ✅ WORKING = author's own device test or multiple
independent confirmations. 🟡 REPORTED = one or more users say it works,
not independently verified. ⚪ UNVERIFIED = claimed, no test evidence, or
reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

> ⚠️ **Safety first:** **Relock is impossible** (command disabled;
> forcing it has hard-bricked a device). **Back up boot/recovery/vbmeta
> and keep a working firmware in the neighbouring slot before any boot
> experiment** — after ~7 failed boots a slot is marked unbootable and
> auto-switches; if the neighbouring slot has no working bootloader chain
> and fastboot is unreachable, only EDL remains. Wrong `abl` = hardest
> brick. `fastboot boot` does NOT work on this tablet; only fastbootd in
> stock recovery flashes a kernel. "Don't flash thoughtlessly"
> (4PDA st=1780).

## 1. smith-dog — custom Android kernel with KernelSU (v1.9 → v2.1) 🟡 REPORTED

- **Version:** v1.9, then v2.1 (build #743, KernelSU v3.3.1+).
- **Source / author:** smith-dog (4PDA st=1760, st=1780, Sep–Oct 2026).
  Repo name `smith-dog/kernel-tb371fc` — **no full URL in the saved
  sources, do not guess it**.
- **What it is:** custom Android kernel (4.19.198-perf+) with KernelSU;
  flash `fastboot flash boot boot-v2.1-kspatched-flash.img`, verify
  `/proc/version` shows #743.
- **Works (reported):** driver alignment 21/21 vs factory; charger fix
  (`nvt_set_charger` second branch); keyboard phantom "Spinel" fix;
  backlight; touch 282 points byte-for-byte; charging nodes cleaned;
  DT2W (double-tap-to-wake) via stock native path. Dumaxa's Magisk-patched
  pure version: modules work, "all good". A specific KernelSU manager APK
  is needed or it shows "not patched" (backslashxx KernelSU fork).
- **Warnings:** "Don't flash thoughtlessly" (4PDA st=1780). KernelSU
  manager APK must match the fork. 4PDA st=1760/1780 were Cloudflare-blocked
  to the cloud browser and read via device browser Dec 6, 2026.
- **Date seen:** Oct 2026; read Dec 6, 2026.

## 2. tem423 / tem4230 — Android kernel (audio unresolved) 🟡 REPORTED

- **Version:** `android_kernel_lenovo_tb371fc` (no version number in sources).
- **Source / author:** tem423 / tem4230 (XDA + 4PDA). Repo name
  `tem423/android_kernel_lenovo_tb371fc` — **no full URL in the saved
  sources, do not guess it**. Also cited: the same repo with
  KernelSU_Action.
- **What it is:** custom Android kernel source for the TB371FC.
- **Conflict (unresolved):** "commits appear to fix everything"
  (4PDA st=1680 — reporter's impression, not a test) vs the compiled
  kernel **cannot power on** (XDA p.66, ila-embsys commit 7709a49 build
  attempt); display-off shutdown, abnormal battery, backlight not
  returning — workaround commit `9bc935d` keeps backlight always on;
  **audio issue still unresolved** (XDA p.70). tem423's "originalboot"
  boots (4.19.157-perf+) — but -Ila- found its GPU OPP table changed, so
  it is NOT plain stock.
- **Date seen:** May–Jun 2026; read Dec 6, 2026.

## 3. ila-embsys — kernel sources (tb371fc_defconfig) 🔴 BROKEN / DEAD

- **Version:** commit `7709a49f` (cited in 4PDA st=1460 and XDA p.63).
- **Source / author:** ila-embsys (GitHub).
- **What it is:** kernel sources for the TB371FC, with
  `tb371fc_defconfig`; invite to compile/test.
- **Works / doesn't work (reported):** compilation succeeds (GitHub
  Actions action.yml completes); **booting does not** — the compiled
  kernel cannot power on (XDA p.66–67). Modified tb-q706f kernel "cannot
  power on" / cannot enter Android when packed into original boot.img;
  hardware differs from tb-q706f beyond display, extent unknown; Clang
  mismatch suspected (tb-q706f source includes Android 10-era
  clang-r353983c).
- **Date seen:** Oct 2025 – May 2026; read Dec 6, 2026.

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

## Link table

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| ila-embsys kernel sources | Kernel sources, tb371fc_defconfig, commit 7709a49f (§3) | [ila-embsys/linux-android-msm-lenovo-p12](https://github.com/ila-embsys/linux-android-msm-lenovo-p12) | ✅ live (200) — repo exists; kernel itself does not boot (§3) | Dec 6, 2026 |
| cloudsweets kernel repo | Kernel repo, commit 2b37a5eac4ceeaefc5fba7f6de8d8fbf54d9f8a6 (§4) | [cloudsweets/TB371FC_KERNEL](https://github.com/cloudsweets/TB371FC_KERNEL) | 🔴 DEAD — 404 | Dec 6, 2026 |
| smith-dog kernel | Repo name only, no URL in sources (§1) | `smith-dog/kernel-tb371fc` (no URL — do not guess) | ⚪ URL not in sources | Dec 6, 2026 |
| tem423 kernel | Repo name only, no URL in sources (§2) | `tem423/android_kernel_lenovo_tb371fc` (no URL — do not guess) | ⚪ URL not in sources | Dec 6, 2026 |
| kotC9 kernel | Earliest custom-kernel source in the topic; boots 664, partial function (§5) | [kotC9/tb371fc_kernel](https://github.com/kotC9/tb371fc_kernel) | ✅ live (200) — repo exists; kernel itself is partial, "far from final" (§5) | Dec 6, 2026 |

**Not verified / not in sources:** no full URLs exist for the smith-dog
or tem423 kernel repos, nor for cloudsweets' device-tree / EDK2 repos.
The tem423 "fixes everything" impression (§2) is contradicted by the
cannot-power-on build reports — left as an explicit conflict, not smoothed
over.
