# TB371FC-happification

A catalog of every firmware, ROM, GSI, custom OS, kernel, recovery tool
and fix found for the **Lenovo Xiaoxin Pad Pro 12.7 2023 (TB371FC,
Snapdragon 870 / SM8250, "spinel")** in the forum sweep of Dec 5–6, 2026
— organised so the project can be picked up, compared and tested safely.

**Last verified: 2026-12-06**

> **This catalog contains links only. No firmware, ROM, GSI or other
> binaries are hosted here.** Most stock firmwares are multi-GB Lenovo
> packages, GitHub rejects files over 100 MB, and redistributing
> proprietary Lenovo firmware is not ours to do. Where a link was
> truncated or dead in the source, that is marked explicitly — never
> guessed.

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
   via QFIL Partition Manager before experimenting. Marko does not have
   these backups yet — creating them is step zero. Do not connect to
   Wi-Fi before backing up a clean stock system (per 4PDA header advice).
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

## Status — what the labels mean

| Label | Meaning |
|---|---|
| ✅ WORKING | Author tested it on their own TB371FC *and* at least one independent user confirmed it, or the repo's own docs record a device test |
| 🟡 REPORTED | One or more forum users say it works; not independently confirmed |
| ⚪ UNVERIFIED | Claimed with no test evidence, or reports conflict and are unresolved |
| 🔴 BROKEN / DEAD | The method fails, the link is dead (404), or the work is abandoned with no working result |

Conflicting reports are shown with both sides, dates and authors —
never smoothed over. A claim with one user's report is REPORTED, never
WORKING. A claim with no test is UNVERIFIED, never REPORTED.

## Status table — whole catalog (154 entries, Dec 6, 2026)

| File | ✅ WORKING | 🟡 REPORTED | ⚪ UNVERIFIED | 🔴 BROKEN / DEAD | Total |
|---|---|---|---|---|---|
| stock-firmware.md (+ extras) | 1 | 19 | 9 | 3 | 32 |
| global-ports.md (+ customs) | 0 | 16 | 5 | 2 | 23 |
| recovery-tools.md | 2 | 16 | 3 | 2 | 23 |
| gsi.md | 1 | 11 | 5 | 1 | 18 |
| custom-roms.md | 0 | 3 | 4 | 1 | 8 |
| linux.md | 3 | 2 | 1 | 2 | 8 |
| kernels.md | 0 | 3 | 1 | 2 | 6 |
| modules-and-fixes.md | 1 | 29 | 4 | 2 | 36 |
| **Total** | **8** | **99** | **32** | **15** | **154** |

The 8 ✅ WORKING entries: ZUI 15.0.440 rescue firmware, QFIL/EDL
recovery, fastboot/ADB tooling, TFA 4-speaker GSI fix, and the Desktop
Linux 6.12 working set (KDE/Wayland, touch, Wi-Fi, BT, 4 speakers,
backlight, Adreno 650 OpenGL 4.6 — with no cameras, no suspend, 60 Hz,
no HW video decode, pen unconfirmed, dev paused 2026-11-05).

## Start here

1. Read the safety section above, then
   [`WORKING.md`](WORKING.md) — only ✅ WORKING and 🟡 REPORTED items,
   nothing unverified. If an item is not there, treat it as unproven.
2. Read [`stock-firmware.md`](stock-firmware.md) — know the rescue path
   (440) before touching anything, and back up stock partitions first
   (see [`recovery-tools.md`](recovery-tools.md)).
3. Pick a route from the matrix below. For a safer first test, use **DSU
   Sideloader** for GSIs (keeps stock intact) — see
   [`gsi.md`](gsi.md).
4. Check the entry's status label, warnings, and whether its link is
   live, truncated or dead before planning around it. All links are in
   [`LINKS.md`](LINKS.md).

## Route matrix (honest summary)

| Route | Status | Verdict |
|---|---|---|
| Stock ZUI 16.0.474 (unlocked, rooted/debloated) | 🟡 REPORTED | Most realistic daily driver for Marko's actual tablet; L3 after unlock; touchscreen freezes reported |
| Stock ZUI 16.0.474 (locked CN) | 🟡 REPORTED | Best daily driver **if** the bootloader were locked; Marko's is unlocked, so L1 is already gone |
| Treble GSI (Evolution X, LineageOS, crDroid, Infinity X, E/OS) | 🟡 REPORTED | **Most promising custom-Android route**, not finished: 2 speakers by default (TFA fix exists), pen only via a DSU-only command, camera unresolved, some bank apps refuse |
| TB-Q706F global port (Bunnies/whistlerw) | 🟡 REPORTED | Works but dated (Android 13), QS shade broken after v1.0, slot-A brick risk in 1.5.2; 4-speaker claim disputed |
| ZuxOS / ZUI 17 port (TB320FC) | ⚪ UNVERIFIED | Interesting, unstable: native stylus on ZuxOS, but USB-debugging crash, Play sign-in dead; ZUI 17 beta would not boot for some users |
| Desktop Linux 6.12 (oproskyrin) | ✅ WORKING (working set) | Real, but **not a daily driver**: no cameras, no suspend, 60 Hz, no HW video decode, pen unconfirmed, dev paused 2026-11-05 |
| Desktop Linux 7.1.5 (kletn98 / 4PDA) | ⚪ UNVERIFIED | Claims more (pen, USB/DP) — no public source, unverifiable |
| Custom Android kernels (smith-dog, tem423) | 🟡 / 🔴 mixed | KernelSU kernel v2.1 reported working; tem423 kernels cannot power on |
| Windows 11 ARM | 🔴 BROKEN / DEAD | Dead / paused Sep 29, 2026 — no confirmed boot |

## Files in this catalog

| File | Contents |
|---|---|
| `README.md` | This file — overview, safety, status table, start-here path |
| `WORKING.md` | Only ✅ WORKING and 🟡 REPORTED items, dated and sourced |
| `stock-firmware.md` | Official Lenovo ZUI stock firmwares (474 / 443 / 430 / 440 / 664 / 405) and the OTA chain |
| `stock-firmware-extras.md` | Other stock builds (306 / 309 / 442 / 490 / 543–665 / 154), stock boot images, unverified items |
| `global-ports.md` | TB-Q706F global port v1.0–1.5.4, v03 (deleted), Note4_unlock port, ROW 12.6, ZUI 17, ZuxOS |
| `global-ports-customs.md` | AllexBast, dsafrrot, First custom 664, 664_RUS, pseudo-global 306, DSU GSIs from stock |
| `gsi.md` | Treble GSIs: LineageOS, Evolution X, crDroid, Infinity X, E/OS, RestlessOS — install methods, DSU vs fastboot, speaker problem |
| `custom-roms.md` | ZuxOS, ZUI 17 port, HyperOS, Aurora, ColorOS, Legion port, lddnsk 16.474, First custom |
| `linux.md` | Desktop Linux: oproskyrin 6.12, kletn98 7.1.5, -Ila- / tem4230 branches, Windows 11 ARM status |
| `kernels.md` | Custom Android kernels: smith-dog KernelSU, tem423, ila-embsys, cloudsweets |
| `recovery-tools.md` | TWRP, QFIL/EDL recovery, unlock (sn.img), backup procedures, drivers |
| `modules-and-fixes.md` | Magisk/APatch modules, stylus fix, TFA 4-speaker fix, video drivers, language/russification, debloat |
| `LINKS.md` | Every link in the catalog, as named links in tables, with liveness status |
| `CHANGELOG.md` | Dated record of what changed in each revision |
| `PROMPT.md` | Maintainer prompt — how to add entries, verify, date and label them |

Note: ZUI 17 and ZuxOS appear in both `global-ports.md` and
`custom-roms.md`, and First custom in both `global-ports-customs.md`
and `custom-roms.md` — the two files cover them from different angles
(port vs custom ROM); each entry is labelled the same way in both.

## Coverage / gaps (as of Dec 6, 2026)

- XDA sharing thread 4642987: **71/71 pages read**. Windows thread
  4643112: **3/3 pages read**. GitHub oproskyrin/TB371FC-6.12: fully
  analysed.
- 4PDA topic 1086877 (92 pages): **92/92 read** — sweep complete Dec 6,
  2026. The last two pages (st=600, st=1520) were blocked on all routes
  earlier and were read on fresh device-browser retries the same evening.
  Two spoiler sets could not be expanded in the browser (#1528 Repack /
  Official build download links, #1536 TB320FC file list) — noted where
  they matter; no full page remains unread.
- Link liveness (HEAD-checked Dec 6, 2026, 64 unique URLs):
  29 live (200), 20 behind 4PDA/XDA bot-guard (403 to curl — content
  read in a device browser, not proof of dead), 7 dead (404),
  6 unreachable from this host, 1 returning 403 from the Lenovo CDN
  (430 → 443 OTA — not confirmed dead), 1 unmarked. Dead links:
  PlayIntegrityFix v18.6 tag, ponces/treble_app,
  coder-hhw/Treble-Static-Converter, cloudsweets/TB371FC_KERNEL,
  siamese007 Global ROM backup (Drive), Lycurgus 664 Drive file,
  First custom Drive file.
- Many forum download links are MediaFire / Google Drive / Yandex Disk /
  wdfiles.ru links that were already dead, truncated by the forum
  renderer, or behind registration when read. Those are marked
  `TRUNCATED` / `DEAD` / `No URL in sources` in the entries — never
  guessed.

## The device (Marko's tablet)

- Lenovo Xiaoxin Pad Pro 12.7 2023, model **TB371FC**, Snapdragon 870.
- Bootloader **already unlocked**, stock ZUI.
- **No SIM slot, no baseband, no GPS** — the slot near the power button
  is microSD only.
- Used mainly for manga reading (Yokai) and study.
- **Current ZUI version: UNKNOWN** — check Settings → About before any
  firmware-dependent work. The Linux port's firmware docs target ZUI
  16.0.474.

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
memory. Text only, links only — no binaries. Nothing here has been flashed,
tested or verified by the catalog author; every claim is labelled with its
source status. Maintainer rules: see [PROMPT.md](PROMPT.md).*
