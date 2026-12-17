# Roadmap — where the TB371FC project stands

**Last updated: 2026-12-09.** This is the project status for Marko's
tablet — what exists, what is possible with it, what is still unproven,
and the steps being taken. The catalog files are the evidence; this page
is the plan.

## What we have (Dec 9, 2026)

| Item | What it is | Status | Download |
|---|---|---|---|
| Lineage Improved v1 | Minimalist Android 15 (LineageOS 22.2 GSI base, MisterZtr 20260105) + curated layer: stylus service, refresh-rate RRO, fit-check fix. Independently audited READY, 0 critical errors, Dec 9, 2026. | ✅ Built, audited — **DSU validation on the tablet is the gate; permanent flash is NOT safe until DSU passes** | [Drive folder](https://drive.google.com/drive/folders/1uYjba7AXIkF9D8PeKzQ-eydjf0XRo0wy) |
| TB371FC Linux (desktop) | Mainline Linux 6.12 + Arch + KDE Plasma 6, booting from microSD. Working set: touch, Wi-Fi, BT, 4 speakers, backlight, Adreno 650 OpenGL 4.6. Not a daily driver: no cameras, no suspend, 60 Hz, no HW video decode, pen unconfirmed. | ✅ Built, device-tested (oproskyrin R191/R226) | [Drive folder](https://drive.google.com/drive/folders/1G8lamiUn2LJIa5suqVD0fjwXILDVkN9k) |
| smith-dog kernel v2.2 | Android kernel 4.19.325-perf++, from Lenovo's GPL dump + bring-up patches p1–p371. Flashable boot images. Claims 4× TFA9894 speakers, 144 Hz, touch, Wi-Fi/BT, deep suspend, camera, Venus decode, fingerprint, KernelSU as LKM. | 🟡 Best candidate — **NOT yet validated on the tablet** | [smith-dog/kernel-tb371fc](https://github.com/smith-dog/kernel-tb371fc) |
| Device tree skeleton | Lineage device tree for paladin (TB371FC): BoardConfig, device.mk, lineage_paladin.mk, AndroidProducts.mk, README, vendor blob list (template). Hardware extracted from the stock boot DTB + DTBO. 6 files, 775 lines. | 🔧 Built Dec 9 — **NOT buildable yet** (vendor blobs missing, super size unmeasured, vendor DT missing) | In the kernel + device-tree bundle ([Drive folder](https://drive.google.com/drive/folders/1RU4f7m3YHTWLpy4d7v3oGTYj3DhifhVj)) |
| Kernel + device-tree bundle | Kernel tree (4.19.325, 1.4 GB) + device tree skeleton (6 files) + README, compressed into one archive (`TB371FC-kernel-and-device-tree.tar.xz`, 344,511,760 bytes, SHA-256 `9b348b69…0113c9`) — the kernel + device tree bundle for the ROM work. | ✅ In Drive folder (cleaned up Dec 17, 2026) | [Drive folder](https://drive.google.com/drive/folders/1RU4f7m3YHTWLpy4d7v3oGTYj3DhifhVj) |
| 17 partition backups | boot_a, dtbo_a, recovery_a, persist, vbmeta, modem, and 11 more, dumped and hash-verified Dec 7, 2026. | ✅ Done | [Drive file](https://drive.google.com/file/d/1dbYYXkNJ_W2g2-NkV-SiS1FIMrI6YK85/view?usp=drivesdk) (44,419,345 bytes) |
| Direct 6.12 recovery image | `tb371fc-6.12-direct-recovery-r1.img`, SHA-256 `e7e39b96…57a463`. Built Dec 8 to replace the dead R226 kexec recovery. | 🔧 Built, verified — **never booted on hardware, NOT yet flashed** | In the Linux archive ([Drive folder](https://drive.google.com/drive/folders/1G8lamiUn2LJIa5suqVD0fjwXILDVkN9k)) |
| Dec 7 DSU result | LineageOS 22.2 in DSU: keyboard and Wi-Fi work; **all refresh rates 60/120/144 Hz work** (vendor HWC reports them). Speakers are the most likely failure on first DSU. | ✅ Device-tested | — |

## What is possible with what we have

- **DSU-test Lineage Improved v1 on the tablet right now** — the package
  is audited READY and DSU keeps stock intact. This is the next thing to
  do on the device.
- **Flash and validate the smith-dog v2.2 kernel** — speakers, refresh,
  pen, battery, suspend, brightness, sensors, USB. This decides whether a
  device-specific ROM is real.
- **Keep using desktop Linux 6.12 from microSD** — it works as a side
  experiment; Android stays untouched.
- **Build a device-specific Lineage ROM** — the kernel and the device-tree
  skeleton exist. It is not buildable yet: vendor blobs, super-partition
  measurements, and a build machine are still missing (see below).

## What is still unproven / missing

- **DSU validation of v1** — boot, Play sign-in, app installs, pen,
  4 speakers, 60/120/144 Hz, gestures, reader/notes apps, battery.
  Permanent flash is NOT safe until this passes.
- **smith-dog v2.2 on the tablet** — open issues #1 (charging readback),
  #2 (USB device mode), #4 (VoIP distortion); brightness, sensors and
  pen status unstated in the README.
- **Vendor blobs** — no `vendor.img` / `system.img` in the backups; the
  blob list is a template only. Real blobs must be extracted from a live
  device.
- **Super partition size + dynamic partition list** — unmeasured; needs
  a live device (`blockdev`, `lpdump`).
- **Vendor device tree** — not in the kernel repo (external, 404) and no
  paladin overlay in the stock DTBO; `dtbo.cfg` unwritten.
- **Build machine** — a Lineage tree is 150–250 GB. A shallow sync +
  minimal manifest can shrink the source to ~40–60 GB (only the repos
  paladin needs, from LineageOS GitHub), but build output is still
  30–60 GB, so a full build on the current 87 GB-free VM is borderline.
  This route is being considered, not done.
- **Speakers on GSI** — the most likely first-DSU failure; the TFA
  Profile fix is proven on other GSIs but not yet on v1.
- **Panel variant** — both BOE and Tianma NT36532 nodes exist in the
  DTBO; which one is fitted to this unit is unknown. Camera sensor
  models are also unverified.

## Steps we are taking (in order)

1. **DSU-validate Lineage Improved v1** on the tablet (boot, Play,
   apps, pen, speakers, refresh, gestures, battery). One
   troubleshooting pass only after that.
2. **Flash and validate smith-dog v2.2 kernel** (speakers, refresh, pen,
   battery, suspend, brightness, sensors, USB device mode).
3. **Extract vendor blobs + fstab + build.prop** from the live device
   (or a vendor.img) and generate the real `proprietary-files.txt`.
4. **Measure super size + dynamic partitions** on the live device.
5. **Set up a build machine** for the Lineage tree (shallow sync +
   minimal manifest to keep it small) and attempt a device-specific
   ROM build.
6. **Review the Linux build** in light of what was learned Dec 5–9
   (step 2 of the Dec 9 plan) — whether anything should change, or it
   stays as is.

## Future releases (placeholders)

| Release | What it is | Status |
|---|---|---|
| Lineage Improved v1.1 | v1 + fixes from the DSU validation pass | ⏳ Placeholder — after DSU validation |
| Kernel + device-tree bundle (Drive) | One compressed archive: smith-dog kernel tree + device-tree skeleton + README | ✅ Done — in Drive folder, cleaned up Dec 17, 2026 ([Drive folder](https://drive.google.com/drive/folders/1RU4f7m3YHTWLpy4d7v3oGTYj3DhifhVj)) |
| Device-specific Lineage ROM v0.1 | Lineage built from source for paladin (smith-dog kernel + device tree + vendor blobs) | ⏳ Placeholder — needs steps 2–5 above |
| Direct 6.12 recovery (Drive) | `tb371fc-6.12-direct-recovery-r1.img` once it has booted on hardware | ⏳ Placeholder — not yet flashed |
| Android 16 (LineageOS 23 GSI) | Next GSI base once v1 (Android 15) is pristine | ⏳ Placeholder — not started |

## Dead ends (do not revisit)

- **R226 recovery (4.19 → kexec → 6.12)** — dead. The stock 4.19
  kernel has no KEXEC and no console output; it can never work.
  Do not flash R226.
- **tem423 Android kernel** — archived Nov 29, 2026, author disowns it,
  broken (brightness, sensors/audio, shutdown charging, refresh locked
  at 120, media 0.5×). Do not use.
- **Flashing 6.12 to `boot_a`** — ruled out by Marko (too risky).
- **Relocking the bootloader** — impossible; forcing it hard-bricks.
- **Windows 11 ARM** — dead/paused; no confirmed boot.
- **tem4230's bootable kernel (XDA May 2026)** — display-off shutdown,
  abnormal battery; repo links 404.

---
*Status labels: ✅ built/tested · 🟡 best candidate, unvalidated ·
🔧 built, not yet proven on hardware · ⏳ placeholder. See
`README.md` for the catalog's verification ladder and safety rules.*
