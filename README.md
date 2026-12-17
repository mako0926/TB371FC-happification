# TB371FC-happification

A catalog of every firmware, ROM, GSI, custom OS, kernel, recovery tool
and fix found for the **Lenovo Xiaoxin Pad Pro 12.7 2023 (TB371FC,
Snapdragon 870 / SM8250)** in the forum sweep of Dec 5–6, 2026 — plus
the project's own builds and findings from Dec 7–9, 2026 — organised so
the project can be picked up, compared and tested safely.

**Last verified: 2026-12-09**

> **This catalog contains links only. No firmware, ROM, GSI or other
> binaries are hosted here.** Most stock firmwares are multi-GB Lenovo
> packages, GitHub rejects files over 100 MB, and redistributing
> proprietary Lenovo firmware is not ours to do. Where a link was
> truncated or dead in the source, that is marked explicitly — never
> guessed. The project's own builds (Lineage Improved v1, desktop
> Linux) are linked from Google Drive in [`ROADMAP.md`](ROADMAP.md)
> and below — those are our files, not redistributed Lenovo firmware.

## ⚠️ Safety — read this first

1. **Relocking the bootloader is impossible.** The relock command is
   disabled (`fastboot flashing lock` → "Prc device unlocked, don't
   allow lock"). One user who forced a relock on a related model
   hard-bricked and permanently broke the rotation sensor. The unlock
   state is reportedly memorised in the SoC / e-fuse. **Do not try to
   relock.**
2. **Widevine L1 is lost on unlock and does not come back.** Netflix /
   Prime are SD-only on an unlocked tablet. Magisk "L1" modules only
   spoof the reported level; Netflix still plays SD. The only unverified
   lead is ZUI 16.0.443, with conflicting reports — see
   `stock-firmware.md` §2. No pre-unlock EDL/persist backup exists for
   Marko's tablet, so persist restore is closed.
3. **Back up stock partitions / persist BEFORE anything.** Back up
   `super`, `boot`, `recovery`, `data` (and ideally a full EDL readback)
   via QFIL Partition Manager before experimenting. Marko's 17
   partition dumps (boot, dtbo, recovery, persist, vbmeta, modem…)
   were made Dec 7, 2026 and are on Drive as `backup.zip` — but there
   is still no full EDL readback and no `super` / `system` / `vendor`
   backup. Do not connect to Wi-Fi before backing up a clean stock
   system (per 4PDA header advice).
4. **ZUI 15.0.440 is the rescue firmware.** Repeatedly proven
   brick-recovery base (QFIL + testpoint if needed). It is not a
   daily-driver ROM. See `stock-firmware.md` §4.
5. **Slot A/B bootloader risk is real and contested.** Several tablets
   were bricked by updating to Bunnies' 1.5.2 port / switching slots when
   slot A's primary bootloaders were empty or corrupted. Keep a
   known-good firmware in the neighbouring slot before boot experiments.
   `fastboot boot` does NOT work on this tablet.
6. **Wrong `abl` is the hardest brick.** Never flash another device's
   `abl`/`xbl`, and never reboot if `abl`/`xbl` flashing errored.
7. **Do not flash other people's `super` / `vendor_boot` images**, and
   do not check "Erase All Before Download" in QFIL (linked to bootloops).
8. **Do NOT disable `com.lenovo.ue.device` or `com.zui.safecenter`**
   when debloating — disabling them loses hardware acceleration.
9. **Patch your own boot** from your own firmware; do not trust
   ready-made patched boot images of unknown provenance.
10. **Low battery while flashing can kill the tablet.** Charge fully first.
11. **Windows 11 ARM is dead/paused** (see `linux.md`) — no confirmed
    boot exists. Do not plan around it.
12. **The R226 recovery path is dead** (Dec 9, 2026). The stock 4.19
    kernel has no KEXEC and no console output, so a 4.19 recovery →
    kexec → 6.12 Linux boot can never work. Do not flash R226. The
    replacement — a direct 6.12 recovery image — is built but has never
    booted on hardware; see [`ROADMAP.md`](ROADMAP.md).

## Status — what the labels mean

| Label | Meaning |
|---|---|
| ✅ WORKING | Author tested it on their own TB371FC *and* at least one independent user confirmed it, or the repo's own docs record a device test |
| 🟡 REPORTED | One or more forum users say it works; not independently confirmed |
| ⚪ UNVERIFIED | Claimed with no test evidence, or reports conflict and are unresolved |
| 🔴 BROKEN / DEAD | The method fails, the link is dead (404), or the work is abandoned with no working result |
| 🔧 OUR BUILD | Built by us (Marko/Muse), verified on the bench (hashes, audits) — **not yet proven on the tablet** unless the entry says device-tested |

Conflicting reports are shown with both sides, dates and authors —
never smoothed over. A claim with one user's report is REPORTED, never
WORKING. A claim with no test is UNVERIFIED, never REPORTED.

## Status table — whole catalog (153 entries, Dec 9, 2026)

| File | ✅ WORKING | 🟡 REPORTED | ⚪ UNVERIFIED | 🔴 BROKEN / DEAD | 🔧 OUR BUILD | Total |
|---|---|---|---|---|---|---|
| stock-firmware.md (+ extras) | 1 | 19 | 9 | 3 | 0 | 32 |
| global-ports.md (+ customs) | 0 | 14 | 4 | 2 | 0 | 20 |
| recovery-tools.md | 2 | 16 | 3 | 2 | 0 | 23 |
| gsi.md | 1 | 11 | 5 | 1 | 1 | 19 |
| custom-roms.md | 0 | 3 | 4 | 1 | 0 | 8 |
| linux.md | 3 | 2 | 1 | 2 | 1 | 9 |
| kernels.md | 0 | 3 | 1 | 2 | 0 | 6 |
| modules-and-fixes.md | 1 | 29 | 4 | 2 | 0 | 36 |
| **Total** | **8** | **97** | **31** | **15** | **2** | **153** |

Dec 9 changes vs Dec 6 (154 entries): three duplicate entries removed
(ZuxOS and ZUI 17 were listed in full in both `global-ports.md` and
`custom-roms.md`; "First custom" in both `global-ports-customs.md` and
`custom-roms.md` — each now lives in one file with a pointer in the
other). Two of our own builds added: Lineage Improved v1 (`gsi.md`)
and the direct 6.12 recovery image (`linux.md`).

The 8 ✅ WORKING entries: ZUI 15.0.440 rescue firmware, QFIL/EDL
recovery, fastboot/ADB tooling, TFA 4-speaker GSI fix, and the Desktop
Linux 6.12 working set (KDE/Wayland, touch, Wi-Fi, BT, 4 speakers,
backlight, Adreno 650 OpenGL 4.6 — with no cameras, no suspend, 60 Hz,
no HW video decode, pen unconfirmed, dev paused 2026-11-05).

## Our builds — download

| Build | What it is | Status | Download |
|---|---|---|---|
| Lineage Improved v1 | Minimalist Android 15 (LineageOS 22.2 GSI base) + stylus service, refresh-rate RRO, fit-check fix. Audited READY, 0 critical errors, Dec 9, 2026. | DSU validation is the gate — permanent flash NOT safe until DSU passes | [Drive folder](https://drive.google.com/drive/folders/1uYjba7AXIkF9D8PeKzQ-eydjf0XRo0wy) |
| TB371FC Linux (desktop) | Mainline Linux 6.12 + Arch + KDE Plasma 6 from microSD. Working set device-tested; not a daily driver. | Built, device-tested (oproskyrin R191/R226) | [Drive folder](https://drive.google.com/drive/folders/1G8lamiUn2LJIa5suqVD0fjwXILDVkN9k) |
| Kernel + device-tree bundle | smith-dog kernel tree (4.19.325, 1.4 GB) + device-tree skeleton (6 files) + README, one compressed archive (`TB371FC-kernel-and-device-tree.tar.xz`, 344,511,760 bytes, SHA-256 `9b348b69…0113c9`) — the kernel + device tree bundle for the ROM work | In Drive folder (cleaned up Dec 17, 2026) | [Drive folder](https://drive.google.com/drive/folders/1RU4f7m3YHTWLpy4d7v3oGTYj3DhifhVj) |
| Partition backups | 17 stock partition dumps (boot, dtbo, recovery, vbmeta, persist, etc.), dumped and hash-verified Dec 7, 2026 | Done | [Drive file](https://drive.google.com/file/d/1dbYYXkNJ_W2g2-NkV-SiS1FIMrI6YK85/view?usp=drivesdk) |

Full status, what's possible, and what's still missing:
[`ROADMAP.md`](ROADMAP.md).

## Start here

1. Read the safety section above, then
   [`WORKING.md`](WORKING.md) — only ✅ WORKING and 🟡 REPORTED items,
   nothing unverified. If an item is not there, treat it as unproven.
2. Read [`ROADMAP.md`](ROADMAP.md) — what we have, what is possible,
   and the steps being taken.
3. Read [`stock-firmware.md`](stock-firmware.md) — know the rescue path
   (440) before touching anything, and back up stock partitions first
   (see [`recovery-tools.md`](recovery-tools.md)).
4. Pick a route from the matrix below. For a safer first test, use **DSU
   Sideloader** for GSIs (keeps stock intact) — see
   [`gsi.md`](gsi.md).
5. Check the entry's status label, warnings, and whether its link is
   live, truncated or dead before planning around it. All links are in
   [`LINKS.md`](LINKS.md).

## Route matrix (honest summary)

| Route | Status | Verdict |
|---|---|---|
| Stock ZUI 16.0.474 (unlocked, rooted/debloated) | 🟡 REPORTED | Most realistic daily driver for Marko's actual tablet; L3 after unlock; touchscreen freezes reported |
| Stock ZUI 16.0.474 (locked CN) | 🟡 REPORTED | Best daily driver **if** the bootloader were locked; Marko's is unlocked, so L1 is already gone |
| **Lineage Improved v1 (our GSI build)** | 🔧 OUR BUILD | **The current project:** minimalist Android 15 GSI, audited READY. DSU validation on the tablet is the next step; permanent flash NOT safe until it passes |
| Treble GSI (Evolution X, LineageOS, crDroid, Infinity X, E/OS) | 🟡 REPORTED | Most promising custom-Android route, not finished: 2 speakers by default (TFA fix exists), pen only via a DSU-only command, camera unresolved, some bank apps refuse |
| **Device-specific Lineage ROM (paladin)** | 🔧 OUR BUILD (skeleton) | **In progress:** smith-dog kernel v2.2 (best candidate, unvalidated) + device-tree skeleton. Not buildable yet — vendor blobs, super measurements and a build machine are missing |
| TB-Q706F global port (Bunnies/whistlerw) | 🟡 REPORTED | Works but dated (Android 13), QS shade broken after v1.0, slot-A brick risk in 1.5.2; 4-speaker claim disputed |
| ZuxOS / ZUI 17 port (TB320FC) | ⚪ UNVERIFIED | Interesting, unstable: native stylus on ZuxOS, but USB-debugging crash, Play sign-in dead; ZUI 17 beta would not boot for some users |
| Desktop Linux 6.12 (oproskyrin) | ✅ WORKING (working set) | Real, but **not a daily driver**: no cameras, no suspend, 60 Hz, no HW video decode, pen unconfirmed, dev paused 2026-11-05 |
| Desktop Linux 7.1.5 (kletn98 / 4PDA) | ⚪ UNVERIFIED | Claims more (pen, USB/DP) — no public source, unverifiable |
| Custom Android kernels (smith-dog v2.2 best; tem423 dead) | 🟡 / 🔴 mixed | smith-dog v2.2 is the best kernel found and the ROM starting point — **not yet validated on the tablet**. tem423 is archived and broken; do not use |
| Windows 11 ARM | 🔴 BROKEN / DEAD | Dead / paused Sep 29, 2026 — no confirmed boot |

## Files in this catalog

| File | Contents |
|---|---|
| `README.md` | This file — overview, safety, status table, start-here path |
| `ROADMAP.md` | Project status Dec 9, 2026 — what we have, what's possible, steps, future releases |
| `WORKING.md` | Only ✅ WORKING and 🟡 REPORTED items, dated and sourced |
| `stock-firmware.md` | Official Lenovo ZUI stock firmwares (474 / 443 / 430 / 440 / 664 / 405) and the OTA chain |
| `stock-firmware-extras.md` | Other stock builds (306 / 309 / 442 / 490 / 543–665 / 154), stock boot images, unverified items |
| `global-ports.md` | TB-Q706F global port v1.0–1.5.4, v03 (deleted), Note4_unlock port, ROW 12.6 |
| `global-ports-customs.md` | AllexBast, dsafrrot, First custom, 664_RUS, pseudo-global 306, DSU GSIs from stock |
| `gsi.md` | Treble GSIs: LineageOS, Evolution X, crDroid, Infinity X, E/OS, RestlessOS — install methods, DSU vs fastboot, speaker problem — plus our Lineage Improved v1 |
| `custom-roms.md` | ZuxOS, ZUI 17 port, HyperOS, Aurora, ColorOS, Legion port, lddnsk 16.474, First custom |
| `linux.md` | Desktop Linux: oproskyrin 6.12, kletn98 7.1.5, -Ila- / tem4230 branches, Windows 11 ARM status — plus our direct 6.12 recovery image |
| `kernels.md` | Custom Android kernels: smith-dog v2.2 (best candidate), tem423 (archived/dead), ila-embsys, cloudsweets, kotC9 |
| `recovery-tools.md` | TWRP, QFIL/EDL recovery, unlock (sn.img), backup procedures, drivers |
| `modules-and-fixes.md` | Magisk/APatch modules, stylus fix, TFA 4-speaker fix, video drivers, language/russification, debloat |
| `LINKS.md` | Every link in the catalog, as named links in tables, with liveness status |
| `CHANGELOG.md` | Dated record of what changed in each revision |
| `PROMPT.md` | Maintainer prompt — how to add entries, verify, date and label them |

Note: ZUI 17 and ZuxOS are covered in full in `custom-roms.md`, with a
pointer in `global-ports.md`; "First custom" is covered in full in
`custom-roms.md`, with a pointer in `global-ports-customs.md`. Each
entry is counted once.

## Coverage / gaps (as of Dec 9, 2026)

- XDA sharing thread 4642987: **71/71 pages read**. Windows thread
  4643112: **3/3 pages read**. GitHub oproskyrin/TB371FC-6.12: fully
  analysed.
- 4PDA topic 1086877 (92 pages): **92/92 read** — sweep complete Dec 6,
  2026. Two spoiler sets could not be expanded in the browser (#1528
  Repack / Official build download links, #1536 TB320FC file list) —
  noted where they matter; no full page remains unread.
- Dec 7–9, 2026, project work (not forum sweep): 17 partition backups
  dumped and hash-verified; Dec 7 DSU booted LineageOS 22.2 (keyboard /
  Wi-Fi work, all refresh rates 60/120/144 Hz work); Lineage Improved v1
  built and independently audited READY; smith-dog kernel v2.2 read and
  cloned locally (1.4 GB); device-tree skeleton built from the stock
  DTB/DTBO; direct 6.12 recovery image built (never booted).
- Link liveness (HEAD-checked Dec 6, 2026, 64 unique URLs; re-checked
  Dec 9 for the new kernel links):
  29 live (200), 20 behind 4PDA/XDA bot-guard (403 to curl — content
  read in a device browser, not proof of dead), 7 dead (404),
  6 unreachable from this host, 1 returning 403 from the Lenovo CDN
  (430 → 443 OTA — not confirmed dead), 1 unmarked. The 7 dead URLs
  were removed from the working link tables Dec 9 and are listed once
  in `LINKS.md` ("Dead links — checked and removed") so the check
  result is kept without linking to 404s. New Dec 9 links (smith-dog
  kernel, tem423 kernel, Lineage v1 Drive, Linux Drive, kernel +
  device-tree bundle Drive file) all return 200.
- Many forum download links are MediaFire / Google Drive / Yandex Disk /
  wdfiles.ru links that were already dead, truncated by the forum
  renderer, or behind registration when read. Those are marked
  `TRUNCATED` / `DEAD` / `No URL in sources` in the entries — never
  guessed.

## The device (Marko's tablet)

- Lenovo Xiaoxin Pad Pro 12.7 2023, model **TB371FC**, Snapdragon 870.
- Bootloader **already unlocked**, stock ZUI **16.0.474**, slot **_a**.
- **No SIM slot, no baseband, no GPS** — the slot near the power button
  is microSD only.
- Used mainly for manga reading (Yokai) and study.
- **Panel: BOE NT36532** (BOE and Tianma variants), 2944×1840,
  30/60/120/144 Hz. (Earlier notes wrote "NT36523" — a transcription
  error; the stock DTBO says NT36532.)
- **Codename note:** Lenovo's OTA files use "spinel"; the kernel and
  the device tree use **paladin** (the device codename). Both refer to
  the TB371FC.
- **Speakers: 4× TFA9894** (QS variant, GPIO 1171 = 1, firmware
  `tfa98xx_QS.cnt`). The stock device tree describes generic WSA881x,
  which does NOT match the real amps.
- **Pen:** NXP CTN730; enabled via `/proc/support_pen` write `1,1`.
- **Battery:** SMB1398 charger, 10200 mAh. **Wi-Fi/BT:** QCA6390.
  **Fingerprint:** Goodix. **USB:** FSA4480.

## Community / discussion

- XDA sharing thread:
  https://xdaforums.com/t/tb371fc-xiaoxin-pad-pro-2023-12-7-sharing-and-support.4642987/page-71
- 4PDA firmware topic: https://4pda.to/forum/index.php?showtopic=1086877
- No dedicated TB371FC-only Telegram channel or Discord server was found
  (searched Dec 6, 2026). Closest: Telegram `t.me/xiaoxinsupport`
  (Russian, largest Lenovo Legion/Xiaoxin owners chat),
  `t.me/UblAndroid` (Lenovo unlock/root, lists TB371FC),
  `t.me/obzorivan` (author channel).
- 4PDA is Russian-only — do not post in English there.

---
*Catalog built Dec 6, 2026 from the saved sweep in
`~/workspace/tb371fc-linux-analysis/RESOURCES.md`,
`~/workspace/tb371fc-linux-analysis/ANALYSIS.md` and the TB371FC side-chat
memory; upgraded Dec 9, 2026 with the kernel, device-tree, v1 and Linux
findings. Text only, links only — no binaries. Nothing here has been flashed,
tested or verified by the catalog author unless the entry says so;
every claim is labelled with its source status. Maintainer rules: see [PROMPT.md](PROMPT.md).*
