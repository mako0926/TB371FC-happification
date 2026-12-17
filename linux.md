# Desktop Linux & Windows 11 ARM

Last verified: 2026-12-09. Device: Lenovo Xiaoxin Pad Pro 12.7 2023
(TB371FC, Snapdragon 870, bootloader unlocked, Widevine L1 already lost).
Desktop operating systems for the TB371FC — **not** better Android.
Linux here means a real desktop OS running alongside (not replacing)
Android. Cross-checked against
`~/workspace/tb371fc-linux-analysis/RESOURCES.md` and `ANALYSIS.md`
(the source of truth for §1).

**Status labels:** ✅ WORKING = author's own device test or multiple
independent confirmations. 🟡 REPORTED = one or more users say it works,
not independently verified. ⚪ UNVERIFIED = claimed, no test evidence, or
reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

> ⚠️ **Safety first:** **Relock is impossible** (command disabled;
> forcing it has hard-bricked a device). **Back up persist/super/boot/
> recovery/dtbo first** — the author of §1 did a full EDL readback (44
> regions, 632 MB) before flashing; Marko's 17 partition dumps were made
> Dec 7, 2026 (boot, dtbo, recovery, persist, vbmeta, modem… — on Drive
> as `backup.zip`, 44,419,345 bytes), but there is still no full EDL
> readback and no `super` / `system` / `vendor` backup. ZUI 15.0.440 is
> the proven rescue firmware (QFIL/EDL). Wrong `abl` = hardest brick.
> Never download someone else's personal rootfs/initrd — it may contain
> live keys and passwords.

## 1. oproskyrin / TB371FC-6.12 — mainline Linux 6.12 + Arch + KDE Plasma 6 ✅ WORKING

- **Version:** Linux 6.12.114; profiles R191 (production), R226 v2
  (latest device-tested, SD150 + USB3 peripheral, 2026-11-01); R241 built,
  **never booted**.
- **Source / author:** oproskyrin (GitHub). Announced on 4PDA Oct 26, 2026
  by iSailren (first public version). Full analysis:
  `~/workspace/tb371fc-linux-analysis/ANALYSIS.md`. **Do NOT copy files
  from the local clone at `~/workspace/tb371fc-linux` into this project**
  — link to the repo instead.
- **What it is:** Arch Linux ARM + KDE Plasma 6 on Linux 6.12, booting
  from microSD via `recovery_b` kexec. Android on internal UFS stays
  completely untouched — reboot normally and you are back in Android.
- **Works (verified — author's device tests):** KDE/Wayland desktop
  (~11 s to desktop), touch (Novatek NT36532), Wi-Fi (QCA6390), Bluetooth,
  4× TFA9894 speakers, backlight, battery gauge, zram, charge limit
  80/75%, main mic, watchdog, Adreno 650 freedreno OpenGL 4.6, Chromium
  GPU (1080p smooth, 1.5–3% dropped frames), microSD ~65–67 MB/s read at
  SDR104 150 MHz (R226), USB3 peripheral (NCM networking only, 3–6 MB/s).
- **Does NOT work (verified):** cameras — front AND rear (camera power
  island unreachable from the recovery boot path); suspend; USB hubs /
  PD / HDMI-DP; hardware video decode (Venus); native 120 Hz display
  (60 Hz via simpledrm framebuffer); 2nd mic; dock pogo pins untested;
  **pen unconfirmed** in the 6.12 track.
- **Constraints (verified):** no prebuilt images — build kernel/modules/
  DTB/initramfs/recovery yourself from your own device backup; firmware
  cannot be redistributed; firmware docs target ZUI 16.0.474; stock
  partition backups mandatory — Marko's 17 dumps were made Dec 7, 2026
  (see the safety note above), but a full EDL readback and a
  `super`/`system`/`vendor` backup are still missing; soft-brick
  risk; never relock. A full install from a clean checkout has never been
  verified. 64 GB+ UHS-I A1/A2 microSD required.
- **Status:** **development paused 2026-11-05**; author's tablet returned
  to stock. No maintainer, no upgrade path.
- **Dec 7–8, 2026, our work on this track:** SD prep complete — p1 20 GiB
  exFAT with the verified Linux payload, p2 99.1 GiB ext4 (`tb371fc-root`)
  with the rootfs extracted (7.1 GB, `/sbin/init` present). **The R226
  recovery path is dead** (Dec 8, 2026): the stock 4.19 kernel has no
  KEXEC and no console output, so a 4.19 recovery → kexec → 6.12 Linux
  boot can never work — R226 never booted to console, do not flash it.
  The replacement is the direct 6.12 recovery image (§6 below). A
  SanDisk 128 GB card reads fine but writes/formats do not stick (cause
  unsettled). Flashing 6.12 to `boot_a` was ruled out by Marko (too risky).
- **Verdict (from ANALYSIS.md):** NOT a daily driver; side experiment
  only on a spare microSD after backups. Desktop Linux, NOT a better
  Android — the Android custom-OS route remains Treble GSI.
- **Date seen:** Dec 6, 2026.

### Sub-tracks in the same repo (do not confuse them)

| Track | State |
|---|---|
| 6.12 kexec track (R191/R226) | ✅ WORKING (see above) |
| 7.1 mainline track (Linux 7.1.8, native boot from recovery) | 🔴 BROKEN / DEAD — does NOT boot on hardware yet; returns to fastboot before Linux USB enumeration (~15 s) |
| 4.19 downstream bridge (author's 4.19.325 kernel + diagnostic initramfs) | ✅ WORKING as diagnostic reference only — boots; proved UFS, microSD, panel, touch+pen registration, `wlan0`; no Bluetooth HCI, no ALSA sound, fuel gauge did not bind |

## 2. kletn98 / Dimonneori — Linux 7.1.5 port (4PDA, no public source) ⚪ UNVERIFIED

- **Version:** Linux 7.1.5 (reported).
- **Source / author:** kletn98 / Dimonneori (4PDA); also co-driver of the
  Windows 11 ARM thread on XDA. Works 1–2 weekend days/week.
- **Claimed (reported only, unverifiable):** DRM graphics, Wayland
  "flies", Hyprland works, battery % + charging, touch driver
  reverse-engineered; claimed GPU/CPU, display, touch, stylus, sound,
  USB, Wi-Fi, Bluetooth (Sep 30, 2026 claim); cameras in development;
  ~27 W charging (per the repo's COMMUNITY_STATUS doc).
- **Gaps:** **no public source tree or release as of Aug 10, 2026**
  (per the TB371FC-6.12 docs) and no Linux files available as of
  Sep 30, 2026. Treat as reports only, not verifiable code.
- **Conflict to note:** the 7.1.5 claim of near-full hardware support
  sits next to the verified 6.12 repo's own 7.1.8 track, which **does
  not boot on hardware at all** (§1). Until kletn98 publishes source or
  a bootable image, the 7.1.5 claims cannot be checked — ⚪, not 🟡.
- **Date seen:** Jul–Oct 2026; read Dec 6, 2026.

## 3. -Ila- — Linux 6.12 + openSUSE Tumbleweed / DTS work 🟡 REPORTED

- **Version:** Linux 6.12 track; DPU/DSI commits (e.g. commit `83b8da2`).
- **Source / author:** -Ila- (4PDA / GitHub `tb371fc-desktop`).
- **What it is:** device-tree and kernel work for desktop Linux; rootfs
  in the `super` partition (sda6), `root=/dev/sda6` in `boot.img` cmdline
  + rootfs ramdisk in `boot.img`; openSUSE Tumbleweed rootfs. Complete
  DTS + overlay restored from original binaries (4PDA st=1720); DTS repo
  `lenovo-tb371fc-dts`, commit `36f79702` (reproduces the original DTB,
  only boot verified).
- **Works (reported):** DPU/DSI commits reach 2944×1840 @ 120 Hz but
  **unstable**; USB + DisplayPort out working (6.12 DTS branch
  `tb371fc-desktop-linux-6.12`); sound the last basic subsystem; draft
  base DTS ported to sm8250 from kernel 6.12 (no overlay yet).
- **Doesn't work (reported):** DRM/Wayland refresh poor, GNOME does not
  launch (older 4.19 + msm driver — judged pointless by -Ila-).
- **-Ila- build detail (4PDA st=1220, #1222–1241, May–Jul 2025):**
  Novatek `nt36xxx` touch driver works
  (`linux-novatek-nt36xxx.zip`, 56.06 KB); his build has Bluetooth +
  both cameras working, sound + brightness broken, stylus/keyboard
  untested. Audio-chip mismatch noted: kernel expects `tfa9879`, the
  tablet has TFA9894.
- **Warnings:** -Ila- (kernel-source sceptic): no sources exist, adapting
  the stock tree is "utopia"; realistic paths are 4.19 + original DTB/DTBO
  or a similar board's DTB.
- **Date seen:** Jun–Oct 2026; read Dec 6, 2026.

## 4. tem4230 — desktop-Linux kernel branch 🟡 REPORTED

- **Version:** `tb371fc-desktop-linux` branch (kernel
  `linux-android-msm-lenovo-p12`).
- **Source:** tem4230 (XDA p.68, May 2026). No full URL for tem4230's
  fork in the saved sources — see `kernels.md` for the Android-kernel
  repos; do not guess the URL.
- **What it is:** desktop-Linux kernel branch; can load any aarch64
  rootfs (put rootfs in `super` partition, `root=/dev/sda6`,
  `rdinit=systemd`).
- **Works (reported):** display/touch/cameras fine (on the older 4.19
  V56.2 downstream environment, not on 6.12).
- **Doesn't work (reported):** backlight, battery, charging, Wi-Fi, audio
  issues — "barely usable"; DRM/Wayland buggy, Xorg on simple-framebuffer
  likely fine.
- **Date seen:** May 2026; read Dec 6, 2026.

## 5. Windows 11 ARM 🔴 BROKEN / DEAD

- **Version:** none — no working boot.img exists.
- **Source:** XDA thread 4643112 (hyunno, dimoneori, yayyyy ooo).
  Read Dec 6, 2026, pp.1–3, posts #1–60, Nov 2023 – Oct 26, 2026.
- **Works:** nothing confirmed. Claim "we have a bootable image UEFI"
  (dimoneori #30, Sep 27, 2026) — but **no confirmed Windows boot/test
  on any page**. A Korean reportedly got Windows running — no screenshots.
  Dimonneori later tested an XDA UEFI image on 4PDA: volume buttons
  navigate but cannot confirm, power button unresponsive, USB dead inside
  UEFI.
- **Doesn't work (reported):** Lenovo kernel + Xiaomi Pad 5 RAMdisk swap
  failed; unpack/repack produced a smaller image that would not even boot
  Android; drivers/devicetree unresolved; proprietary Tfa98x sound
  difficult; Xiaomi Pad 5 port guide fits only partially.
- **Status:** effort **explicitly paused/aborted Sep 29, 2026**
  (dimoneori) in favour of Desktop Linux + Wine. Files shared:
  `twrp_3.7.1.img.zip` (#45, 43.3 MB) and `Mu-tb371fc.img` (2.5 MB, Aug
  2024, no test result). Oct 26 post points to oproskyrin/TB371FC-6.12
  as "practically working" with bugs.
- **Warnings:** Windows port dismissed as "useless and a waste of time"
  by todesengel131 (4PDA st=420); dual-boot wish unfulfilled.
  Partitioning via parted/TWRP unresolved; drivers borrowed from Mi Pad 6
  tool / Xiaomi Pad 5 guide (partial only).
- **Date seen:** Nov 2023 – Oct 2026; read Dec 6, 2026.

## 6. Direct 6.12 recovery image — our build (Dec 8, 2026) 🔧 OUR BUILD

- **Version:** `tb371fc-6.12-direct-recovery-r1.img`, 104,857,600 bytes,
  SHA-256 `e7e39b9674f9f918e9a06723c0746ae12a20e1015f21ee2050b7c35c1d57a463`.
- **What it is:** a 6.12 Linux recovery image that boots directly from
  `recovery_a` (display via DTB simple-framebuffer, 2944×1840, backlight
  built in) — built to replace the dead R226 kexec recovery (§1). It
  replaces r226 in `recovery_a`; it is **not** a `boot_a` image (flashing
  6.12 to `boot_a` was ruled out by Marko as too risky).
- **Status: built and hash-verified, never booted on hardware, NOT yet
  flashed.** On Dec 8, 2026, `recovery_a` and disabled `vbmeta_a` were
  written and read-back verified, and stock Android booted afterwards.
  A recovery boot-loop followed (the `reboot recovery` misc flag was
  never cleared by the custom recovery) and was fixed with
  `fastboot erase misc` via Bugjaeger.
- **Download:** not yet uploaded to Drive. Local only
  (`~/workspace/tb371fc-build/images/`).
- **Date seen:** Dec 8, 2026.

## Link table

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| TB371FC Linux (desktop) — our build files | Mainline Linux 6.12 + Arch + KDE build, one zstd archive (§1, §6) | [Drive folder](https://drive.google.com/drive/folders/1G8lamiUn2LJIa5suqVD0fjwXILDVkN9k) | ✅ our files, private folder (cleaned up Dec 17, 2026) | Dec 17, 2026 |
| oproskyrin/TB371FC-6.12 | Mainline Linux 6.12 + Arch + KDE repo (§1) | [oproskyrin/TB371FC-6.12](https://github.com/oproskyrin/TB371FC-6.12) | ✅ live (200) | Dec 6, 2026 |
| TB371FC-6.12 README (EN) | Repo README, install + hardware matrix | [README.en.md](https://github.com/oproskyrin/TB371FC-6.12/blob/main/README.en.md) | ✅ live (200) | Dec 6, 2026 |
| tb371fc-desktop devicetree | -Ila- complete DTS + overlay, branch tb371fc (§3) | [tb371fc-desktop/devicetree](https://github.com/tb371fc-desktop/devicetree/tree/tb371fc) | ✅ live (200) | Dec 6, 2026 |
| ila-embsys kernel | Kernel sources, tb371fc_defconfig (§3, §4; see kernels.md) | [ila-embsys/linux-android-msm-lenovo-p12](https://github.com/ila-embsys/linux-android-msm-lenovo-p12) | ✅ live (200) | Dec 6, 2026 |
| XDA Windows 11 ARM thread p.3 | Windows 11 ARM attempt, posts #41–60 (§5) | [XDA thread 4643112, page 3](https://xdaforums.com/t/im-making-a-boot-img-for-booting-windows-11-arm-on-lenovo-pad-pro-12-7.4643112/page-3) | ⚪ guarded — 403 to curl and to text fetch (XDA bot-guard); content read via device browser | Dec 6, 2026 |

**Not verified / not in sources:** no repo or files exist in the saved
sources for the kletn98 / Dimonneori Linux 7.1.5 port (§2) — do not guess
a URL. No full URL exists for tem4230's desktop-Linux fork (§4). The
7.1.5 claims (§2) and the verified non-booting 7.1.8 track (§1) are in
direct tension; the 7.1.5 claims stay ⚪ until source or a bootable image
appears.
