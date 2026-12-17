# Changelog

**Last verified: 2026-12-17**

## 2026-12-17 — Drive cleanup: three labeled folders, links updated

### What changed

- **Drive reorganized into three clearly labeled private folders**,
  one per build, each with its archive(s) and a README:
  - `TB371FC - Lineage Improved v1 (Android 15 GSI)` — ROM zip
    (1,529,904,818 bytes) + docs archive + README.
  - `TB371FC - Kernel and Device Tree (ROM)` — kernel + device-tree
    bundle (`TB371FC-kernel-and-device-tree.tar.xz`, 344,511,760
    bytes) + README.
  - `TB371FC - Desktop Linux (6.12)` — one zstd archive
    (`TB371FC-desktop-linux-6.12.tar.zst`, 3,011,035,061 bytes:
    rootfs tarball + recovery image + payload + installer + docs)
    + README.
  - Partition backups preserved as `TB371FC-partition-backups.zip`
    (44,419,345 bytes) at Drive root.
- **Old Drive copies removed.** The previous Lineage v1 folder,
  Linux folder, and loose kernel bundle were deleted by Marko;
  the catalog links now point to the new folders. New folders are
  private (not shared by link).
- Local master copies on the build machine are untouched.

## 2026-12-09 — Catalog upgrade: kernel + device tree, v1 + Linux links, dead-link cleanup, ROADMAP.md

### What changed

- **New status totals (153 entries across 8 category files):** ✅ WORKING
  8, 🟡 REPORTED 97, ⚪ UNVERIFIED 31, 🔴 BROKEN / DEAD 15,
  🔧 OUR BUILD 2. Per file: stock-firmware 1/19/9/3/0 (32);
  global-ports (+ customs) 0/14/4/2/0 (20); recovery-tools 2/16/3/2/0
  (23); gsi 1/11/5/1/1 (19); custom-roms 0/3/4/1/0 (8); linux
  3/2/1/2/1 (9); kernels 0/3/1/2/0 (6); modules-and-fixes 1/29/4/2/0
  (36). Down from 154: three duplicate entries removed (see below).
  New label 🔧 OUR BUILD for items built by us, verified on the bench,
  not yet proven on the tablet.
- **New file: `ROADMAP.md`.** Project status Dec 9, 2026 — what we have
  (with downloads), what is possible, what is still unproven, the steps
  being taken, placeholders for future releases (v1.1, device-specific
  ROM v0.1, kernel + device-tree bundle, direct 6.12 recovery, Android
  16), and dead ends not to revisit.
- **New download links (our builds):** Lineage Improved v1 Drive folder,
  TB371FC Linux Drive folder, and the kernel + device-tree bundle Drive
  file (`TB371FC-kernel-and-device-tree-20261209.tar.xz`, 344,511,760
  bytes, SHA-256 `9b348b69…0113c9`), in `README.md`, `gsi.md`, `linux.md`,
  `kernels.md` (§8), `LINKS.md` (new "Our builds" section) and
  `ROADMAP.md`. The bundle link was added once the upload finished
  Dec 9 — no link was invented.

### Deduplication (entries now live in one file, pointer in the other)

- **ZuxOS** and **ZUI 17**: full entries stay in `custom-roms.md`
  (§1, §2); `global-ports.md` §5–§6 are now short pointers.
- **"First custom"**: full entry stays in `custom-roms.md` §8;
  `global-ports-customs.md` §9 is now a short pointer.
- **DSU GSIs from stock**: full coverage stays in `gsi.md`;
  `global-ports-customs.md` DSU section is now a pointer.
- **TFA 4-speaker fix**: full detail stays in `modules-and-fixes.md`
  §1; `gsi.md` §8 is now a summary + pointer, with a note that the fix
  is deliberately not in Lineage Improved v1 yet.
- **`/proc/support_pen`**: full detail stays in `modules-and-fixes.md`
  §2; `gsi.md` pen section is now a pointer.
- **Modules on 474** (PlayIntegrityFix v18.6, ZuiTranslator,
  `ZUI_MOD.zip`, `magisk_474.img.txt`): full entries stay in
  `modules-and-fixes.md` (§5c, §6); removed from the `stock-firmware.md`
  §1 table and the `custom-roms.md` link table (pointers left).
- **Pseudo-global 306**: full entry stays in `global-ports-customs.md`
  §11; `stock-firmware-extras.md` row is now a pointer.
- **Lenovo Software Fix PC app**: full entry stays in
  `recovery-tools.md` §7; `modules-and-fixes.md` §8 row is now a pointer.
- No file was entirely obsolete — all 15 files hold unique content, so
  the cleanup was at the entry level, not the file level.

### Dead links removed from working tables

- The 7 URLs that returned 404 on Dec 6 (PlayIntegrityFix v18.6 tag,
  ponces/treble_app, coder-hhw/Treble-Static-Converter,
  cloudsweets/TB371FC_KERNEL, siamese007 Global ROM backup, Lycurgus
  664 Drive file, "First custom" Drive file) were removed from the
  per-file link tables. The check result is kept once in `LINKS.md`
  ("Dead links — checked and removed") so nobody re-adds them blind.
  **Link totals:** 61 unique URLs in the working tables (33 live, 20
  bot-guard, 6 unreachable, 1 Lenovo CDN 403, 1 unmarked).

### New knowledge folded in (Dec 7–9, 2026)

- **Panel correction:** the panel is **NT36532** (BOE and Tianma
  variants), 2944×1840, 30/60/120/144 Hz. The catalog already used
  NT36532 in `linux.md`; no "NT36523" occurred anywhere in the repo
  (the error was only in working notes). Device codename is **paladin**
  (kernel defconfigs); Lenovo OTA files use "spinel" — both noted in
  `README.md`.
- **smith-dog kernel v2.2** (`kernels.md` §1, rewritten): 4.19.325-perf++,
  Lenovo GPL dump + p1–p371 patches, GPL-2.0, latest release v2.2
  (Nov 2, 2026, build #789), 15 stars. Claims, open issues #1/#2/#4,
  and the verdict — best candidate, acceptable ROM starting point, NOT
  yet validated on the tablet. Repo URL now known and HEAD-checked 200;
  cloned locally (1.4 GB).
- **tem423 kernel** (`kernels.md` §2): **ARCHIVED Nov 29, 2026, author
  disowns it, broken** — downgraded to 🔴 BROKEN / DEAD. Repo URL now
  known (200, archived).
- **ila-embsys** (`kernels.md` §3): clarified — the repo is now a
  mainline desktop-Linux 6.12.30 tree (updated Dec 5, 2026), NOT an
  Android kernel; the Android attempt still does not boot.
- **Device-tree skeleton** (`kernels.md` §8, new): built Dec 9, 2026
  (6 files, 775 lines) from the stock DTB/DTBO; hardware confirmed
  (NT36532, Novatek touch, NXP CTN730 pen, KTZ8866A/B backlight, QCA6390,
  SMB1398 + 10200 mAh, Goodix, FSA4480); DT's WSA881x speakers do NOT
  match the real 4× TFA9894. Not buildable yet (vendor blobs, super
  measurements, vendor DT, build machine missing). Shallow sync +
  minimal manifest note (~40–60 GB source, still 30–60 GB output).
- **Lineage Improved v1** (`gsi.md` §0, new): Android 15 GSI package,
  audited READY (0 critical errors, two independent audits), DSU
  validation is the gate, permanent flash NOT safe until it passes.
- **Dec 7 DSU** (`gsi.md`, `WORKING.md`): LineageOS 22.2 in DSU —
  keyboard/Wi-Fi work, **all refresh rates 60/120/144 Hz work**.
- **Desktop Linux** (`linux.md` §1, §6): 17 partition backups done
  (Dec 7, `backup.zip` on Drive); SD prep complete; **R226 recovery
  path is dead** (no KEXEC); direct 6.12 recovery image built Dec 8
  (verified, never booted, NOT flashed).
- **Backup status** (`recovery-tools.md` §4, `README.md`): the "Marko
  has no backups" line is now wrong for the 17 partitions — corrected;
  a full EDL readback and `super`/`system`/`vendor` backup are still
  missing.

## 2026-12-06 — Sweep completion update: 4PDA 92/92, OTA chain, kotC9 kernel, First custom corrected

### What changed

- **4PDA sweep complete.** All 92 pages of topic 1086877 are now read and
  saved (XDA sharing 71/71 and Windows thread 3/3 were already complete).
  The last two pages (st=600, st=1520) were blocked on all routes earlier
  and were read on fresh device-browser retries Dec 6, ~23:44 and ~23:46
  EST. Two spoiler sets could not be expanded in the browser (#1528
  Repack / Official build links, #1536 TB320FC file list) — noted in the
  entries they touch. No page remains unread.
- **New status totals (154 entries across 8 category files):** ✅ WORKING
  8, 🟡 REPORTED 99, ⚪ UNVERIFIED 32, 🔴 BROKEN / DEAD 15. Per file:
  stock-firmware 1/19/9/3 (32); global-ports 0/16/5/2 (23);
  recovery-tools 2/16/3/2 (23); gsi 1/11/5/1 (18); custom-roms 0/3/4/1
  (8); linux 3/2/1/2 (8); kernels 0/3/1/2 (6); modules-and-fixes 1/29/4/2
  (36). The full OTA-chain table (9 link rows) is counted as links in
  `LINKS.md`, not as separate catalog entries.
- **Link totals:** 64 unique URLs (was 47) — 29 live (200), 20 behind
  4PDA/XDA bot-guard (403 to curl), 7 dead (404), 6 unreachable from this
  host, 1 returning 403 from the Lenovo CDN (430 → 443 OTA — not
  confirmed dead), 1 unmarked. New dead links: Lycurgus 664 Drive file
  and First custom Drive file (both Drive 404, Dec 6, 2026).
- **WORKING.md:** 37 entries now (3 ✅, 34 🟡) — added "First custom"
  and the kotC9 kernel.

### Findings folded in from the late-sweep pages (read Dec 6, 2026)

- **Full OTA chain (Alaska05, 4PDA st=860, #865, Oct 31, 2024):** direct
  Lenovo CDN links with sizes for 306→650, 405→440, 440→650, 490→650,
  543→650, 575→650, 650→664, 664→16.0.430 (4.83 GB), 430→443. Seven
  HEAD-check 200; the 430→443 link returns 403. Added as a table in
  `stock-firmware.md` (OTA chain section) and in `LINKS.md`.
- **440 mirrors (4PDA st=1000):** Yandex mirror
  `disk.yandex.ru/d/SrvdAYxAJ5UmQg` — HEAD 200, added to
  `stock-firmware.md` §4. QFIL flash takes ~5–7 min once started; if it
  hangs half an hour it never started — re-enter EDL (st=100, #105).
  **Serial-number caution (st=100, #110/#120):** `sn.img` edits and
  header-440 flashes were both reported to change the device serial shown
  in fastboot.
- **Relock proof (4PDA st=1260 + st=20/st=860):** `fastboot flashing lock`
  returns "Prc device unlocked, don't allow lock" (Bunnies); the Q706F
  `abl.img` + lock experiment fails and leaves only testpoint (AllexBast,
  st=860, #868); bootloaders are signed, no private key (XDA Renate via
  st=860, #871). Already reflected in the safety sections; no status
  change.
- **kotC9 kernel (4PDA st=200, #202/#206, Jul 2024):** earliest
  custom-kernel source in the topic — Q706F sources rebuilt with TB371FC
  config, boots 664, partial function ("far from final"). New §5 in
  `kernels.md`, repo link HEAD 200. postmarketOS + vendor kernel stops at
  ramdisk (kotC9, st=1220) — noted in `kernels.md` §7.
- **"First custom" corrected (4PDA st=60 + st=80 + st=100):** was
  ⚪ UNVERIFIED ("no test reports") in `global-ports-customs.md` §9 while
  🟡 REPORTED in `custom-roms.md` §8 — now 🟡 in both, with the full
  install details (Flashall.bat, both A/B slots, APatch code
  `xiaoxin2023`, no OTA, clean-stock variant), the Drive file (now 404),
  and the unresolved APatch-missing dispute (two users vs the author,
  st=80, #93–101). dsafrrot's custom (§8) gains the no-Google-Play-out-
  of-the-box report and the missing header-script link (st=100, #111–117).
- **GSI speaker root cause, deeper layer (4PDA st=1340 + st=1360, Oct
  2025):** rotation handling is ZUI's custom AudioService in
  `services.jar` (message 48) + `audio.primary.kona.so` HAL + Dolby —
  NOT Dolby alone. Added to `gsi.md` §8 and `modules-and-fixes.md` §1.
  The TFA Profile fix stays ✅ WORKING; this explains why it works.
- **TWRP three-sided conflict (st=380 vs st=1180 vs st=800):** no-image
  report vs two "fully working" reports, with post links p=132973312 and
  p=132977891 — added to `recovery-tools.md` §1.
- **QFIL fixes (st=560, st=240, st=600):** battery-reconnect fix (voltage
  sag), the 9008 recovery sequence (440 QFIL → fastboot 644 → port
  START.bat → wipe), QFILHelper "press 4, not 5", after-error reboot into
  EDL — added to `recovery-tools.md` §2. `sn.img`-first unbrick and the
  DEVICE STATE check — added to §3. `.bat` fixes (one folder;
  `chcp 65001`) — added to §5.
- **Port updates (st=720, st=980):** 1.5.4 UPDATE_ONLY (GCam 8.8) and
  1.5.5 UPDATE_ONLY (keyboard fix) direct freemyip URLs — both HEAD
  unreachable, not confirmed dead. Battery dispute (Denchik777 2× vs
  whistlerw 9–10 h SOT vs "1.5.3 fixed battery life") and the 1.5.2
  face-recognition crash — added to `global-ports.md` §1.
- **474 blue-green front camera (4PDA st=1520, #1523–1525, Dec 2025):**
  in video calls/messengers/Yandex Telemost the front-camera face is
  blue-green, intermittently; stock Camera app fine; no fix found.
  Added to `stock-firmware.md` §1. **ZUI 17 Telegram storage bug
  (st=1520, #1529):** Telegram cannot save photos or install APKs from
  itself — added to the ZUI 17 entries. **AP501U ≈ AP500U (st=1520,
  #1531–1535):** same stylus, newer revision; detection problems on any
  model; wdfiles.ru/Oye2 confirmed as the working vendor link — added to
  `modules-and-fixes.md` §2. **474 QPST announcement (lddnsk, st=1520,
  #1528, Dec 7, 2025):** corroborates the 474 QPST Tool row; repack +
  official-build links inside unexpanded spoilers, not extracted.
- **-Ila- Linux detail (4PDA st=1220):** Novatek `nt36xxx` touch driver
  works; his build has Bluetooth + both cameras working, sound +
  brightness broken; audio-chip mismatch `tfa9879` vs TFA9894 — added to
  `linux.md` §3.
- **Heating report (4PDA st=100, #103):** 50°C desktop, 79°C games, 91°C
  stress, persisting across two firmware/rusifier combos — first thermal
  complaint in the topic; recorded in the sweep notes, not tied to one
  build, so no catalog entry change.
- **File sizes:** stock-firmware (18.7 KB), recovery-tools (17.4 KB),
  LINKS.md (18.1 KB), modules-and-fixes (16.5 KB) and custom-roms
  (15.7 KB) now exceed the reorganization's ~15 KB per-file guideline —
  the excess is the folded sweep findings, kept whole rather than split
  so section references stay intact. `PROMPT.md` now records the 15 KB
  figure as a guideline, not a hard limit; no evidence was deleted to
  hit a size target.

## 2026-12-06 — Reorganization: status labels, link tables, WORKING.md, PROMPT.md, st=1120/1140

### What changed

- **Verification ladder formalized.** All entries now carry exactly one status label with exact definitions: ✅ WORKING (author device test + independent confirmation, or repo's own docs), 🟡 REPORTED (one or more forum users say it works), ⚪ UNVERIFIED (no test evidence, or unresolved conflict), 🔴 BROKEN / DEAD (method fails or link 404). The old `Verified / Reported / Unverified` labels are replaced everywhere; claims were downgraded where the evidence did not support the old label.
- **New status totals (146 entries across 8 category files):** ✅ WORKING 8, 🟡 REPORTED 94, ⚪ UNVERIFIED 31, 🔴 BROKEN / DEAD 13. Per file: stock-firmware 1/18/9/2 (30); global-ports 0/15/4/1 (20); recovery-tools 2/14/3/2 (21); gsi 1/11/5/1 (18); custom-roms 0/3/4/1 (8); linux 3/2/1/2 (8); kernels 0/2/1/2 (5); modules-and-fixes 1/29/4/2 (36).
- **Link tables.** Every link-bearing entry is now a named Markdown link in a table (Item | What it is | Link | Status | Date seen). Liveness was checked by HEAD request on Dec 6, 2026 (read-only, no binaries downloaded). Catalog-wide, 47 unique URLs: 20 live (200), 17 behind 4PDA/XDA bot-guard (403 to curl — content read in a device browser Dec 6, not proof of dead), 5 dead (404), 4 unreachable from this host, 1 unmarked. Dead: PlayIntegrityFix v18.6 tag, ponces/treble_app, coder-hhw/Treble-Static-Converter, cloudsweets/TB371FC_KERNEL, siamese007 Global ROM backup (Drive). No URL was guessed or repaired; truncated links stay truncated.
- **New file: `WORKING.md`.** Only ✅ WORKING and 🟡 REPORTED items, each dated and sourced — 3 ✅ WORKING, 32 🟡 REPORTED (35 entries). Drawn from the modules file and the catalog generally (stock 440 rescue, TFA 4-speaker fix, DSU pen command, Linux 6.12 working set, TWRP/QFIL recovery, 430 → 474 OTA path). Unverified, dead and broken items are excluded on purpose and listed at the foot of the file. (Correction during assembly: the ZUI 16.0.443 L1 entry was removed from WORKING.md — its reports conflict, so it is ⚪ UNVERIFIED, not REPORTED.)
- **New file: `PROMPT.md`.** A maintainer prompt replacing Marko's original prompts ("load pages into memory", "download it all, upload to GitHub"). It encodes: the real goal (safe, honest, working catalog, NOT a binary mirror), the verification ladder with exact definitions, the no-guessing-links rule, the no-binary-hosting rule (GitHub 100 MB limit, proprietary Lenovo firmware), the safety rules, dating rules, conflict-handling, and the 7-step procedure for adding a new entry.
- **`README.md` rewritten (short).** Safety first, then the status ladder, a dated per-file status table, a "start here" path, and the route matrix. Coverage and gaps are dated.
- **`LINKS.md` rebuilt.** Was a bare-URL dump; now named-link tables grouped by category file, with liveness status and date seen, plus a main-sources table.
- **Files split to stay under ~15 KB:** `stock-firmware.md` (17,491 B) split into `stock-firmware.md` (14,931 B) + `stock-firmware-extras.md` (2,951 B, other builds / boot images / unverified); `global-ports.md` (15,762 B) split into `global-ports.md` (11,105 B, Q706F family / ZUI 17 / ZuxOS) + `global-ports-customs.md` (5,109 B, AllexBast / dsafrrot / First custom / 664_RUS / pseudo-global 306 / DSU). All other files were already under 15 KB.
- **Downgrades applied in this pass:** ZUI 17.0.313 boot → ⚪ (was presented as working; one user praised it, another tried 4x and it would not boot); V L A D S. LineageOS → ⚪ (launcher hang, unanswered 4-speaker question); kletn98 Linux 7.1.5 → ⚪ (no public source); ila-embsys kernel → 🔴 (compiles, never boots); cloudsweets repos → 🔴 (repo 404, uncompiled/unproven); ZUI 16.0.443 L1 → ⚪ (conflicting locked-CN reports).

### 4PDA st=1120 and st=1140 incorporated (read Dec 6, 2026, device browser)

- **st=1120 (posts #1122-1141, Jan 22-Feb 17, 2025):** stock 430 to 474 OTA path that worked (glazunoff); Lenovo Software Fix PC app reports device unsupported - BROKEN; DSU dual-boot AOSP 15/16 from Developer options, cannot choose system at boot; speaker dispute (papa.top: 4 speakers on global 1.5.3 vs "in all GSIs only 2 speakers") - now resolved by the TFA fix; XPen stylus cursor not displayed on 474 (unanswered); patch-your-own-boot rule (wrong boot hangs at writing boot_a).
- **st=1140 (posts #1142-1161, Feb 17-Mar 1, 2025):** ZUI_MOD.zip (1.26 MB, Play Market works, no VPN) REPORTED; magisk_474.img.txt (96 MB, patched boot for 474) REPORTED with patch-your-own-boot warning; PlayIntegrityFix v18.6 - certification reported achievable Feb 2025, but the release link now returns 404 - DEAD, and the conflict with XDA p.63 ("no solution found") is shown with both dates; ZuiTranslator (repo, 200) - REPORTED; stylus-on-474 failure (rafa333: connects, battery shown, button reacts, no screen response) - reported broken, unresolved; persist backup warning (Bunnies: anyone with an unlocked tablet should dump persist); Bunnies staying on ZUI because the speaker problem on ports was unsolved at the time (superseded by the TFA fix, Jul-Sep 2026).

### Conflicts resolved / shown (both sides, dates, authors)

- **GSI speakers:** Feb 2025 dispute (4 on global vs 2 on GSI) resolved by the TFA Profile fix (Jul-Sep 2026, confirmed by two users).
- **Play Integrity:** XDA p.63 "no solution found" vs Bunnies Feb 2025 "certification achieved with v18.6" - both shown with dates; v18.6 link now 404, so the entry is DEAD and no substitute version is offered.
- **"664 is Russian":** corrected - stock 664 with patched boot for APatch is not Russian by itself; Russian comes only from the APatch modules afterwards (st=160, Jul 2024).
- **Stylus on 474:** failure report (rafa333, Feb 2025) kept alongside the polipan module success - different setups, unresolved, not smoothed over.
- **Speakers on ports:** papa.top (Feb 2025) "4 speakers work on global 1.5.3" vs Bunnies (Feb 2025) "staying on ZUI, can't solve speakers on ports" - both shown; entry UNVERIFIED.
- **ZUI 17 port boot:** glazunoff praise vs mk321 4x no-boot vs androgen2007 "removed after hours" - unresolved, UNVERIFIED.
- **Slot A/B bootloader dispute:** whistlerw vs Bunnies (st=580) - unresolved, shown with both theories.
- **440 set_active b fix:** works (siamese007) vs fails (polipan, same page) - both shown.
- **664 direct install:** works (papa.top/Platum) vs bootloop (PointStable) - both shown.
- **Citation conflicts flagged:** HyperOS has two post IDs (137054221 vs 129275118); post 140670302 is cited for both lddnsk custom 16.474 and stock 474 QPST - both flagged "verify before use".

### Could NOT be verified

- Whether 16.0.443 restores L1; whether the stylus works on 16.0.474; whether ZUI 17 boots; whether the Q706F port gives 4 speakers; whether the 440-EDL backup method applies on ZUI 16; whether a full QFIL partition restore works (one user: it did not).
- Liveness of 4PDA/XDA links beyond the 403 bot-guard; the Mega folder and the Treble database site gave no response at all; freemyip port host unreachable twice; magisk_474.img.txt timed out (not confirmed dead).
- No full URLs exist in sources (none invented) for: TFA fix Drive file and liboemcrypto Drive file (IDs only), polipan's stylus module, Bunnies fix attachments, A65X video-driver zip, smith-dog and tem423 kernel repos, Evolution X / crDroid / E/OS / RestlessOS GSI downloads, AndyYan SourceForge LOS 21 build, second ZuxOS Drive file, aalexanderr ZUI 17 rebuild Drive file, V L A D S. LineageOS GitHub URL, kletn98 7.1.5 source, MediaFire 440/405 files (IDs only).

## 2026-12-06 - Initial catalog (commits 8fd72df5, a1fd9d6a)

- First catalog built from the Dec 5-6, 2026 forum sweep: README, stock-firmware, global-ports, gsi, custom-roms, linux, kernels, recovery-tools, modules-and-fixes, LINKS.md. Link-only, no binaries. XDA sharing 71/71 pages, Windows thread 3/3, 4PDA sweep roughly half done at build time.
