# Custom Android kernels

Custom kernels for the TB371FC's Android side. Stock kernel is 4.19
(`4.19.157-perf+` / `4.19.198-perf+` in the sources). Kernel work is the
least-verified area in the sweep: several repos exist, few boot.

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

---

## 1. smith-dog — custom Android kernel with KernelSU (v1.9 → v2.1)

- **Version:** v1.9, then v2.1 (build #743, KernelSU v3.3.1+)
- **Source / author:** smith-dog (4PDA st=1760, st=1780).
- **Link:** Repo name `smith-dog/kernel-tb371fc` (given verbatim in the
  sources — no full URL in the saved sources, do not guess it).
- **What it is / for:** Custom Android kernel (4.19.198-perf+) with
  KernelSU; flash `fastboot flash boot boot-v2.1-kspatched-flash.img`,
  verify `/proc/version` shows #743.
- **Works (Reported):** Driver alignment 21/21 vs factory; charger fix
  (`nvt_set_charger` second branch); keyboard phantom "Spinel" fix;
  backlight; touch 282 points byte-for-byte; charging nodes cleaned;
  DT2W (double-tap-to-wake) via stock native path. Dumaxa's Magisk-patched
  pure version: modules work, "all good". A specific KernelSU manager APK
  is needed or it shows "not patched" (backslashxx KernelSU fork).
- **Warnings:** "Don't flash thoughtlessly" (4PDA st=1780). KernelSU
  manager APK must match the fork.
- **Date seen:** Oct 2026.

## 2. tem423 / tem4230 — Android kernel (audio unresolved)

- **Version:** `android_kernel_lenovo_tb371fc` (no version number in sources)
- **Source / author:** tem423 / tem4230 (XDA + 4PDA).
- **Link:** Repo name `tem423/android_kernel_lenovo_tb371fc` (given
  verbatim in the sources — no full URL in the saved sources, do not guess
  it). Also cited: the same repo with KernelSU_Action.
- **What it is / for:** Custom Android kernel source for the TB371FC.
- **Works (Reported):** "Commits appear to fix everything" (4PDA st=1680
  — reporter's impression, not a test). tem423's "originalboot" boots
  (4.19.157-perf+) — but -Ila- found its GPU OPP table changed, so it is
  NOT plain stock.
- **Doesn't work (Reported):** Compiled kernel cannot power on (XDA p.66,
  ila-embsys commit 7709a49 build attempt); display-off shutdown, abnormal
  battery, backlight not returning — workaround commit `9bc935d` keeps
  backlight always on; audio issue still unresolved (XDA p.70).
- **Date seen:** May–Jun 2026.

## 3. ila-embsys — kernel sources (tb371fc_defconfig)

- **Version:** Commit `7709a49f` (cited in 4PDA st=1460 and XDA p.63)
- **Source / author:** ila-embsys (GitHub).
- **Link:** https://github.com/ila-embsys/linux-android-msm-lenovo-p12
  (given verbatim).
- **What it is / for:** Kernel sources found for the TB371FC, with
  `tb371fc_defconfig`; invite to compile/test.
- **Works / doesn't work (Reported):** Compilation succeeds (GitHub
  Actions action.yml completes); booting does not — the compiled kernel
  cannot power on (XDA p.66–67). Modified tb-q706f kernel "cannot power
  on" / cannot enter Android when packed into original boot.img; hardware
  differs from tb-q706f beyond display, extent unknown; Clang mismatch
  suspected (tb-q706f source includes Android 10-era clang-r353983c).
- **Date seen:** Oct 2025 – May 2026.

## 4. cloudsweets — kernel / device-tree / EDK2 repos (uncompiled)

- **Version:** No version in sources.
- **Source / author:** cloudsweets (GitHub, cited in 4PDA st=1300).
- **Link:** https://github.com/cloudsweets/TB371FC_KERNEL (commit
  `2b37a5eac4ceeaefc5fba7f6de8d8fbf54d9f8a6` — given verbatim in sources).
  Also cited: `android_device_lenovo_TB371FC` and
  `android_bootable_bootloader_edk2_tbay` (same author, no URLs in sources).
- **What it is / for:** Kernel, device-tree and EDK2 bootloader repos for
  the TB371FC.
- **Works / doesn't work:** **Uncompiled / unproven** (Reported, Oct 2025).
- **Date seen:** Oct 2025.

## 5. Patched KernelSU custom kernel (4PDA header, misc)

- **Version:** "Patched KSU custom kernel" — no version in sources.
- **Source / author:** 4PDA topic header (Misc section).
- **Link:** No link in saved sources (header entry only).
- **What it is / for:** Listed in the 4PDA header as a resource.
- **Works / doesn't work:** No test reports in the saved sources.
- **Date seen:** Header entry, current as of Nov 2, 2026.

## 6. Kernel build notes (from the sources)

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
- Kernel 4.19 is called "зашквар" (bad) by Bunnies, compared with Realme
  Android 14 devices on kernel 6.1; kernel/efficiency affects autonomy,
  smoothness and speed (4PDA st=320).
- Konabess GPU undervolt works; OC cap 683 MHz (XDA p.63).
- **Custom kernel is unlikely** — "build devicetree yourself only,
  existing devicetree unstable/unusable" (4PDA st=1740).
