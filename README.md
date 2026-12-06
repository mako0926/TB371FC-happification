# TB371FC-happification

A catalog of every firmware, ROM, GSI, custom OS, kernel, recovery tool and fix
found for the **Lenovo Xiaoxin Pad Pro 12.7 2023 (TB371FC, Snapdragon 870 /
SM8250, "spinel")** in the forum sweep of Dec 5–6, 2026 — organised so the
project can be picked up, compared and tested safely.

> **This catalog contains links only. No firmware, ROM, GSI or other binaries
> are hosted here.** Most stock firmwares are multi-GB Lenovo packages, many
> original download links are dead or truncated in the forums, and GitHub
> rejects files over 100 MB. Where a link was truncated or dead in the source,
> that is marked explicitly — never guessed.

Sources for everything in this catalog (read Dec 5–6, 2026):

- XDA thread 4642987 — "TB371FC Xiaoxin Pad Pro 2023 12.7 sharing and
  support" — **all 71 pages read**
- XDA thread 4643112 — "I'm making a boot-img for booting Windows 11 ARM" —
  **all 3 pages read**
- 4PDA topic 1086877 — "Lenovo Xiaoxin Pad Pro 12.7 (2023) — Прошивки" —
  92 pages, sweep in progress at time of writing (see "Coverage" below)
- GitHub [oproskyrin/TB371FC-6.12](https://github.com/oproskyrin/TB371FC-6.12)
  — fully analysed in `../tb371fc-linux-analysis/ANALYSIS.md`

## The device (Marko's tablet)

- Lenovo Xiaoxin Pad Pro 12.7 2023, model **TB371FC**, Snapdragon 870.
- Bootloader **already unlocked**, stock ZUI.
- **No SIM slot, no baseband, no GPS** — the slot near the power button is
  microSD only.
- Used mainly for manga reading (Yokai) and study.
- **Current ZUI version: UNKNOWN** — check Settings → About before any
  firmware-dependent work. The Linux port's firmware docs target ZUI 16.0.474.

## ⚠️ Safety — read this first

These are the load-bearing facts of this project. They are repeated in the
relevant category files.

1. **Relocking the bootloader is impossible.** The relock command is disabled
   (`fastboot flashing lock` → "Prc device unlocked, don't allow lock" /
   "Don't allow lock"). One user who forced a relock on a related model
   hard-bricked and permanently broke the rotation sensor. The unlock state is
   reportedly memorised in the SoC / e-fuse. **Do not try to relock.**
2. **Widevine L1 is lost on unlock and does not come back.** Netflix / Prime
   are SD-only on an unlocked tablet. Magisk "L1" modules only spoof the
   reported level; Netflix still plays SD. The only unverified lead is
   ZUI 16.0.443, with conflicting reports (some say it restored full-HD
   Netflix on locked CN devices, others stayed L3 until cache clear +
   reinstall). No pre-unlock EDL/persist backup exists for Marko's tablet, so
   persist restore is closed.
3. **Back up stock partitions / persist BEFORE anything.** Back up `super`,
   `boot`, `recovery`, `data` (and ideally a full EDL readback) via QFIL
   Partition Manager before experimenting. Marko does not have these backups
   yet — creating them is step zero. Do not connect to Wi-Fi before backing
   up a clean stock system (per 4PDA header advice).
4. **ZUI 15.0.440 is the rescue firmware.** It is the repeatedly proven
   brick-recovery base (QFIL + testpoint if needed). It is not a daily-driver
   ROM. See `stock-firmware.md`.
5. **Slot A/B bootloader risk is real and contested.** Several tablets were
   bricked (black screen, blinking backlight, PC not detecting) by updating
   to Bunnies' 1.5.2 port / switching slots when slot A's primary bootloaders
   were empty or corrupted. Keep a known-good firmware in the neighbouring
   slot before boot experiments; after ~7 failed boots a slot is marked
   unbootable and the device auto-switches. Do not switch slots casually.
   `fastboot boot` does NOT work on this tablet.
6. **Wrong `abl` is the hardest brick.** Flashing an incorrect `abl`
   partition is repeatedly cited as the worst failure mode. Never flash
   another device's `abl`/`xbl`, and never reboot if `abl`/`xbl` flashing
   errored.
7. **Do not flash other people's `super` / `vendor_boot` images**, and do not
   check "Erase All Before Download" in QFIL (linked to bootloops).
8. **Do NOT disable `com.lenovo.ue.device` or `com.zui.safecenter`** when
   debloating — disabling them loses hardware acceleration (UDS / Real Time
   Engine is the launcher renderer ↔ GPU scheduler link).
9. **Low battery while flashing can kill the tablet.** Charge fully first.
10. **Windows 11 ARM is dead/paused** (see `linux.md` / Windows section) —
    no confirmed boot exists. Do not plan around it.

## Workability matrix (honest summary)

| Route | Status | Verdict |
|---|---|---|
| Stock ZUI 16.0.474 (locked CN) | Reported — latest stock, smooth, L1 intact *if locked* | Best daily driver **if** the bootloader were locked; Marko's is unlocked, so L1 is already gone |
| Stock ZUI 16.0.474 (unlocked, rooted/debloated) | Reported — works, touchscreen freezes reported, L3 | Most realistic daily driver for Marko's actual tablet |
| Treble GSI (Evolution X, LineageOS, crDroid, Infinity X, E/OS) | Reported — boots and runs, mostly in DSU | **Most promising custom-Android route**, not finished: 2 speakers by default (TFA fix exists, see `modules-and-fixes.md`), pen only via a DSU-only command, camera unresolved, some bank apps refuse |
| ZuxOS / ZUI 17 port (TB320FC) | Reported — boots, conflicting reports | Interesting, unstable: native stylus on ZuxOS, but USB-debugging crash, Play sign-in dead, Wi-Fi-less bricks reported; ZUI 17 beta would not boot for some users |
| TB-Q706F global port (Bunnies/whistlerw) | Reported — boots, Android 13 base | Works but dated (A13), stereo-only sound, QS shade broken after v1.0, slot-A brick risk in 1.5.2 |
| Desktop Linux 6.12 (oproskyrin) | Verified from source + author device tests | Real, but **not a daily driver**: no cameras, no suspend, 60 Hz, no HW video decode, pen unconfirmed, dev paused 2026-11-05 |
| Desktop Linux 7.1.5 (kletn98 / 4PDA) | Reported only, no public source | Claims more (pen, USB/DP) — unverifiable |
| Custom Android kernels (smith-dog, tem423) | Reported / uncompiled | KernelSU kernel v2.1 reported working; tem423 kernels cannot power on / display-off shutdown |
| Windows 11 ARM | Reported — no confirmed boot | Dead / paused Sep 29, 2026 |

**Labels used in every entry:** `Verified` = confirmed by the source
author's own device test or by the repo's own docs; `Reported` = one or more
forum users say it works, not independently verified; `Unverified` = claimed
with no test evidence, or reports conflict. Conflicting reports are shown
side by side, not smoothed over.

## Files in this catalog

| File | Contents |
|---|---|
| `README.md` | This file — overview, safety, matrix |
| `stock-firmware.md` | Official Lenovo ZUI stock firmwares (405 / 430 / 440 / 443 / 474 / 664 …) and the OTA chain |
| `global-ports.md` | TB-Q706F global port, Bunnies/whistlerw ports, AllexBast / dsafrrot customs, pseudo-global 306 |
| `gsi.md` | Treble GSIs: LineageOS, Evolution X, crDroid, Infinity X, E/OS, RestlessOS, AOSP — install methods, DSU vs fastboot |
| `custom-roms.md` | ZuxOS, ZUI 17 port, HyperOS, Aurora, ColorOS port, first-custom 664 |
| `linux.md` | Desktop Linux: oproskyrin 6.12 (full), kletn98 7.1.5, -Ila- / tem4230 desktop branches, Windows 11 ARM status |
| `kernels.md` | Custom Android kernels: smith-dog KernelSU, tem423, ila-embsys, cloudsweets |
| `recovery-tools.md` | TWRP, QFIL/EDL recovery, unlock (sn.img), backup procedures, drivers |
| `modules-and-fixes.md` | Magisk/APatch modules, stylus fix, TFA 4-speaker fix, video drivers, language/russification, debloat |

## How to use this catalog

1. Read the safety section above, then `stock-firmware.md` — know the
   rescue path (440) before touching anything.
2. Pick a route from the matrix. For a safer first test, use **DSU
   Sideloader** for GSIs (keeps stock intact) — see `gsi.md`.
3. Check the entry's "Works / Doesn't work / Unverified" and its warnings;
   check whether its link is live, truncated or dead before planning around it.
4. Back up stock partitions first (see `recovery-tools.md`).

## Coverage / gaps (as of Dec 6, 2026)

- XDA sharing thread: **71/71 pages read**. Windows thread: **3/3 pages read**.
- 4PDA topic 1086877 (92 pages): sweep in progress — roughly half read at
  catalog build time, working backwards from st=1820; the older half
  (st=0–~1260) was still being read. Entries here come only from pages
  actually read and saved; the catalog should be re-checked against the
  remaining 4PDA pages when the sweep finishes.
- Known blocked pages at build time (Cloudflare Turnstile on cloud browsers;
  retry on device browser): st=1220, 1260, 1340, 1360, 1520.
- Many forum download links are MediaFire / Google Drive / Yandex Disk /
  wdfiles.ru / Lanzou links that were already dead, truncated by the forum
  renderer, or behind registration when read. Those are marked
  `Link truncated` / `Link reported dead` / `Link not exposed` in the entries.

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
source status.*
