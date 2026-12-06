# Desktop Linux & Windows 11 ARM

Desktop operating systems for the TB371FC — **not** better Android. Linux
here means a real desktop OS running alongside (not replacing) Android.

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

---

## 1. oproskyrin / TB371FC-6.12 — mainline Linux 6.12 + Arch + KDE Plasma 6

- **Version:** Linux 6.12.114; profiles R191 (production), R226 v2
  (latest device-tested, SD150 + USB3 peripheral, 2026-11-01); R241 built,
  never booted.
- **Source / author:** oproskyrin (GitHub). Announced on 4PDA Oct 26, 2026
  by iSailren (first public version).
- **Link:** https://github.com/oproskyrin/TB371FC-6.12
  (README: https://github.com/oproskyrin/TB371FC-6.12/blob/main/README.en.md)
  — **do NOT copy files from the local clone at `~/workspace/tb371fc-linux`
  into this project** (execution-risk rule; link to the repo instead).
- **What it is / for:** Arch Linux ARM + KDE Plasma 6 on a Linux 6.12
  kernel, booting from microSD via `recovery_b` kexec. Android on internal
  UFS stays completely untouched — reboot normally and you are back in
  Android. Full analysis: `../tb371fc-linux-analysis/ANALYSIS.md`.
- **Works (Verified — author's device tests):** KDE/Wayland desktop (~11 s
  to desktop), touch (Novatek NT36532), Wi-Fi (QCA6390), Bluetooth, 4×
  TFA9894 speakers, backlight, battery gauge, zram, charge limit 80/75%,
  main mic, watchdog, Adreno 650 freedreno OpenGL 4.6, Chromium GPU
  (1080p smooth, 1.5–3% dropped frames), microSD ~65–67 MB/s read at
  SDR104 150 MHz (R226), USB3 peripheral (NCM networking only, 3–6 MB/s).
- **Does NOT work (Verified):** Cameras — front AND rear (camera power
  island unreachable from the recovery boot path); suspend; USB hubs / PD /
  HDMI-DP; hardware video decode (Venus); native 120 Hz display (60 Hz via
  simpledrm framebuffer); 2nd mic; dock pogo pins untested; **pen
  unconfirmed** in the 6.12 track.
- **Constraints (Verified):** No prebuilt images — build kernel/modules/
  DTB/initramfs/recovery yourself from your own device backup; firmware
  cannot be redistributed; firmware docs target ZUI 16.0.474; stock
  partition backups mandatory and Marko does not have them; soft-brick
  risk; never relock. A full install from a clean checkout has never been
  verified. 64 GB+ UHS-I A1/A2 microSD required.
- **Status:** **Development paused 2026-11-05**; author's tablet returned
  to stock. Mainline 7.1 track does not boot on hardware. No maintainer,
  no upgrade path.
- **Verdict (from ANALYSIS.md):** NOT a daily driver; side experiment only
  on a spare microSD after backups. Desktop Linux, NOT a better Android —
  the Android custom-OS route remains Treble GSI.
- **Date seen:** Dec 6, 2026.

### Sub-tracks in the same repo (do not confuse them)

| Track | State |
|---|---|
| 6.12 kexec track (R191/R226) | Works (see above) |
| 7.1 mainline track (Linux 7.1.8, native boot from recovery) | **Does NOT boot on hardware yet** — returns to fastboot before Linux USB enumeration (~15 s) |
| 4.19 downstream bridge (author's 4.19.325 kernel + diagnostic initramfs) | Boots; diagnostic reference only (UFS, microSD, panel, touch+pen registration, `wlan0`; no Bluetooth HCI, no ALSA sound, fuel gauge did not bind) |

## 2. kletn98 / Dimonneori — Linux 7.1.5 port (4PDA, no public source)

- **Version:** Linux 7.1.5 (reported)
- **Source / author:** kletn98 / Dimonneori (4PDA); also co-driver of the
  Windows 11 ARM thread on XDA. Works 1–2 weekend days/week.
- **Link:** No repo / no files in the saved sources. 4PDA is Russian-only;
  do not post in English there.
- **What it is / for:** Independent desktop-Linux port, reported with
  near-full hardware support.
- **Works (Reported only, unverifiable):** DRM graphics, Wayland "flies",
  Hyprland works, battery % + charging, touch driver reverse-engineered;
  claimed GPU/CPU, display, touch, stylus, sound, USB, Wi-Fi, Bluetooth
  (Sep 30, 2026 claim); cameras in development.
- **Doesn't work / gaps:** **No public source tree or release as of
  Aug 10, 2026** (per the TB371FC-6.12 docs) and no Linux files available
  as of Sep 30, 2026. Treat as reports only, not verifiable code.
- **Date seen:** Jul–Oct 2026.

## 3. -Ila- — Linux 6.12 + openSUSE Tumbleweed / DTS work

- **Version:** Linux 6.12 track; DPU/DSI commits (e.g. commit `83b8da2`)
- **Source / author:** -Ila- (4PDA / GitHub `tb371fc-desktop`).
- **Link:** https://github.com/tb371fc-desktop/devicetree/tree/tb371fc
  (given verbatim in 4PDA st=1720 — complete DTS + overlay restored from
  original binaries). Kernel repo:
  https://github.com/ila-embsys/linux-android-msm-lenovo-p12
  (given verbatim). DTS repo `lenovo-tb371fc-dts`, commit `36f79702`
  (reproduces the original DTB, only boot verified).
- **What it is / for:** Device-tree and kernel work for desktop Linux on
  the TB371FC; rootfs in the `super` partition (sda6), `root=/dev/sda6` in
  `boot.img` cmdline + rootfs ramdisk in `boot.img`; openSUSE Tumbleweed
  rootfs.
- **Works (Reported):** DRM/Wayland refresh poor, GNOME does not launch
  (older 4.19 + msm driver — judged pointless by -Ila-); DPU/DSI commits
  reach 2944×1840 @ 120 Hz but **unstable**; USB + DisplayPort out working
  (6.12 DTS branch `tb371fc-desktop-linux-6.12`), sound the last basic
  subsystem; draft base DTS ported to sm8250 from kernel 6.12 (no overlay
  yet).
- **Warnings:** -Ila- (kernel-source sceptic): no sources exist, adapting
  the stock tree is "utopia"; realistic paths are 4.19 + original DTB/DTBO
  or a similar board's DTB.
- **Date seen:** Jun–Oct 2026.

## 4. tem4230 — desktop-Linux kernel branch

- **Version:** `tb371fc-desktop-linux` branch (kernel
  `linux-android-msm-lenovo-p12`)
- **Source / author:** tem4230 (XDA p.68).
- **Link:** Repo cited as `linux-android-msm-lenovo-p12` under tem4230 /
  ila-embsys in the sources — no full URL given for tem4230's fork;
  see `kernels.md` for the Android-kernel repos. Do not guess the URL.
- **What it is / for:** Desktop-Linux kernel branch; can load any aarch64
  rootfs (put rootfs in `super` partition, `root=/dev/sda6`,
  `rdinit=systemd`).
- **Works (Reported):** Display/touch/cameras fine (on the older 4.19
  V56.2 downstream environment, not on 6.12).
- **Doesn't work (Reported):** Backlight, battery, charging, Wi-Fi, audio
  issues — "barely usable"; DRM/Wayland buggy, Xorg on simple-framebuffer
  likely fine.
- **Date seen:** May 2026.

## 5. Windows 11 ARM — DEAD / PAUSED

- **Version:** None — no working boot.img exists.
- **Source / author:** XDA thread 4643112 (hyunno, dimoneori, yayyyy ooo).
- **Link:** https://xdaforums.com/t/im-making-a-boot-img-for-booting-windows-11-arm-on-lenovo-pad-pro-12-7.4643112/page-3
- **What it is / for:** Attempt to boot Windows 11 ARM on the TB371FC.
- **Works:** Nothing confirmed. Claim "we have a bootable image UEFI"
  (dimoneori #30) — but **no confirmed Windows boot/test on any page**.
  A Korean reportedly got Windows running — no screenshots. Dimonneori
  later tested an XDA UEFI image on 4PDA: volume buttons navigate but
  cannot confirm, power button unresponsive, USB dead inside UEFI.
- **Doesn't work (Reported):** Lenovo kernel + Xiaomi Pad 5 RAMdisk swap
  failed; unpack/repack produced a smaller image that would not even boot
  Android; drivers/devicetree unresolved; proprietary Tfa98x sound
  difficult; Xiaomi Pad 5 port guide fits only partially.
- **Status:** Effort **explicitly paused/aborted Sep 29, 2026**
  (dimoneori) in favour of Desktop Linux + Wine. File shared:
  `twrp_3.7.1.img.zip` (#45, 43.3 MB) and `Mu-tb371fc.img` (2.5 MB, Aug
  2024, no test result). Oct 26 post points to oproskyrin/TB371FC-6.12
  as "practically working" with bugs.
- **Warnings:** Windows port dismissed as "useless and a waste of time"
  by todesengel131 (4PDA st=420); dual-boot wish unfulfilled.
  Partitioning via parted/TWRP unresolved; drivers borrowed from Mi Pad 6
  tool / Xiaomi Pad 5 guide (partial only).
- **Date seen:** Nov 2023 – Oct 2026.
