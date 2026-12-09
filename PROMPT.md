# Maintainer prompt — TB371FC-happification catalog

Copy this prompt when asking an agent (or a future you) to maintain this
repo. It replaces the original prompts ("load pages into memory",
"download it all, upload to GitHub").

---

## The real goal

Maintain a **safe, honest, working catalog** of firmware, ROMs, GSIs,
kernels, recovery tools, modules and fixes for the Lenovo Xiaoxin Pad Pro
12.7 2023 (**TB371FC**, Snapdragon 870 / SM8250, "spinel"), bootloader
unlocked, Widevine L1 already lost.

This repo is a **catalog of links and evidence — NOT a binary mirror**.
No firmware, ROM, GSI or other binary is ever hosted here. Most stock
firmwares are multi-GB Lenovo packages, GitHub rejects files over 100 MB,
and redistributing proprietary Lenovo firmware is not ours to do. If a
task asks you to download or upload a binary, stop and say so: that is
out of scope.

The reader is one person (Marko) with one tablet, used mainly for manga
reading (Yokai) and study. He has no pre-unlock EDL/persist backup, his
current ZUI version is unknown, and he has never dumped his partitions.
Every entry must be written so he can judge, before touching anything,
whether it is safe to try, what it actually does, and what is still
unproven.

## Source of truth

- `~/workspace/tb371fc-linux-analysis/RESOURCES.md` and `ANALYSIS.md` —
  cross-check every claim against these. Do not re-read forums to
  re-derive what is already recorded there.
- XDA thread 4642987 (71/71 pages read), XDA thread 4643112 (3/3),
  4PDA topic 1086877 (92/92 pages read Dec 6, 2026 — entries come only
  from pages actually read and saved).
- Dec 7–9, 2026 project findings (kernel, device tree, v1, Linux,
  DSU, backups) — recorded in `ROADMAP.md` and the Dec 9 `CHANGELOG.md`
  entry. Cross-check new claims against those before adding them.
- `~/workspace/tb371fc-linux` is a local clone of
  [oproskyrin/TB371FC-6.12](https://github.com/oproskyrin/TB371FC-6.12)
  — read text only. Never run, build, install or execute anything from
  it, never run git/shell commands inside it, never copy its files
  elsewhere. Link to the GitHub repo; do not copy files from it.
- **Hardware facts (Dec 9, 2026, from the stock DTB/DTBO):** panel is
  **NT36532** (BOE and Tianma variants), 2944×1840, 30/60/120/144 Hz —
  never "NT36523". Device codename is **paladin** (kernel defconfigs);
  Lenovo OTA files use "spinel". Speakers are 4× TFA9894 (QS variant,
  GPIO 1171 = 1); the stock DT's WSA881x does not match the real amps.

## The verification ladder — exact definitions, use exactly one label per entry

- ✅ **WORKING** — the author tested it on their own TB371FC *and* at
  least one independent user confirmed the same result, or the repo's own
  docs record a device test. (Example: the TFA 4-speaker fix — qianxu +
  Dimonneori. Example: the Linux 6.12 track — author device tests.)
- 🟡 **REPORTED** — one or more forum users say it works; not
  independently confirmed, or the author's own test is not documented.
  Most of this catalog lives here. Say who reported it.
- ⚪ **UNVERIFIED** — claimed with no test evidence, or reports conflict
  and are unresolved. Say what is missing.
- 🔴 **BROKEN / DEAD** — the method fails, the link is dead (404), or
  the work is abandoned with no working result. Say what failed and when.
- 🔧 **OUR BUILD** — built by us (Marko/Muse), verified on the bench
  (hashes, audits) — **not yet proven on the tablet** unless the entry
  says device-tested. (Example: Lineage Improved v1 — audited READY,
  DSU validation pending. Example: the direct 6.12 recovery image —
  built and hash-verified, never booted.) Our builds do NOT go in
  `WORKING.md` until they are device-tested; they live in `ROADMAP.md`.

Downgrade unsupported claims. Never invent workability, versions, or
URLs. A claim with one user's report is REPORTED, never WORKING. A claim
with no test is UNVERIFIED, never REPORTED. `WORKING.md` lists ONLY
✅ WORKING and 🟡 REPORTED items — nothing else.

## No-guessing-links rule

- Links are named Markdown links with a short description, in tables
  (Item | What it is | Link | Status | Date seen).
- Copy URLs verbatim from the source. **Never guess, complete, or repair
  a URL.** A truncated link is marked TRUNCATED and left as-is. A Drive
  file ID with no full URL stays a file ID with the note "no full URL in
  sources, do not guess it".
- Check each URL's liveness with a HEAD request
  (`curl -I -L --max-time 10`) or `browser.open` — read-only. **NEVER
  download firmware/ROM binaries, never sign in.**
- Interpret results honestly: 200 = live. 404 on GitHub = the release/tag
  is gone — mark DEAD. 403 from 4PDA/XDA via curl is their bot-guard, NOT
  proof the link is dead (those pages were read in a device browser);
  mark it "403 via curl — bot-guard" and keep the entry. A timeout is
  "unreachable from this host — not confirmed dead", never DEAD.

## No-binary-hosting rule

- GitHub rejects files over 100 MB; stock firmwares are multi-GB.
- Do not host, upload, or attach binaries of any kind: no firmware, ROM,
  GSI, boot image, vendor image, or module zip. Link to the original
  source only.
- **Exception (Dec 9, 2026, by Marko's explicit request):** the project's
  own builds may be **linked** from our Google Drive — Lineage Improved
  v1, the TB371FC Linux build files, and (once uploaded) the kernel +
  device-tree bundle. These are our files, not redistributed Lenovo
  firmware. The links go in `README.md`, `ROADMAP.md`, `LINKS.md` (new
  "Our builds" section) and the relevant category file. Never invent a
  Drive link — if the upload has not finished, write a placeholder line
  saying so.
- Dead/truncated links are marked, not repaired. A dead link does not
  make the entry disappear — the entry stays, labelled 🔴 DEAD, so the
  next person knows it was checked and found dead. Dec 9, 2026: the 7
  URLs that returned 404 were removed from the working link tables and
  are listed once in `LINKS.md` ("Dead links — checked and removed") —
  keep that list, do not re-add a dead URL to a working table without
  re-checking it first.

## Safety rules — never soften these

1. **No relock.** The relock command is disabled; forcing it has
   hard-bricked a device and permanently broken the rotation sensor.
2. **L1 is gone.** Widevine L1 is lost on unlock and does not come back.
   Magisk "L1" modules only spoof the reported level; Netflix still
   plays SD. The only unverified lead is ZUI 16.0.443, with conflicting
   reports — present both sides, never as settled.
3. **Back up persist / super / boot first.** Creating backups is step
   zero, before any flashing. Marko has no pre-unlock EDL/persist
   backup; say so wherever it matters.
4. **440 is rescue.** ZUI 15.0.440 is the proven brick-recovery base
   (QFIL + testpoint if needed) — not a daily-driver ROM.
5. **Wrong abl = hardest brick.** Never flash another device's `abl` /
   `xbl`; never reboot if `abl` / `xbl` flashing errored.
6. **Don't disable `com.lenovo.ue.device` / `com.zui.safecenter`.**
   Disabling them loses hardware acceleration.
7. **Patch your own boot** from your own firmware; do not trust
   ready-made patched boot images of unknown provenance.
8. **Review AI-assembled scripts before running them.** Several entries
   carry this warning in the sources — keep the warning attached.

## Dating rules

Every entry carries: **post date** (when the forum post was made),
**date read** (Dec 5–6, 2026 for the current sweep), and **version date**
where known (firmware version, module version, release date). Every file
carries a header line: `Last verified: 2026-12-06` (update the date only
when the file was actually re-checked). Never present a date you did not
read in a source. If a date is unknown, write "date unknown" — do not
guess.

## Conflict-handling

Show both sides with dates and authors; never smooth a conflict over.
Examples already in the catalog: the `/proc/support_pen` command works
in DSU but not via fastboot/TWRP flash; Play Integrity had "no solution
found" (XDA p.63) and later a reported certification with PlayIntegrityFix
v18.6 (Bunnies, Feb 2025) whose link is now 404; ZUI 16.0.443 restored L1
for some locked-CN users and not for others; the ZUI 17 port was praised
by one user and would not boot for another. When new evidence resolves a
conflict, say what changed it and when — do not delete the losing side;
note it as superseded with its date.

## How to add a new entry

1. **Source** — find the original post (forum, author, post number /
   page). Quote or paraphrase exactly what it says; do not embellish.
2. **Date** — record the post date, today's date as date read, and the
   version date if the entry names one.
3. **Status** — assign exactly one label from the ladder, using the
   definitions above. If in doubt, downgrade.
4. **Link check** — HEAD-request every URL in the entry; record the
   result (200 / 403 bot-guard / 404 DEAD / timeout) with the check date.
   Never guess a URL; never download a binary.
5. **Safety pass** — check the entry against the safety rules above.
   If it touches relock, abl, persist, debloat exclusions, or
   ready-made boot images, attach the relevant warning.
6. **Changelog** — add a dated entry to `CHANGELOG.md` describing what
   was added/changed and why, with the new status counts if they moved.
7. **WORKING.md** — if the entry is ✅ WORKING or 🟡 REPORTED, add it
   there too. If it is ⚪ UNVERIFIED or 🔴 BROKEN / DEAD, it stays out.

## Format rules

- Text-only Markdown. No binaries, no screenshots embedded (link them).
- Aim for ~15 KB per file as a readability guideline, not a hard limit:
  verified additions may push a file past it (stock-firmware,
  recovery-tools, LINKS.md and modules-and-fixes.md all grew past 15 KB
  in the Dec 6 sweep-completion update). Keep a file whole rather than
  splitting it when splitting would break section references — never
  delete evidence to hit a size target.
- Keep the file set: `README.md` (overview, safety, matrix),
  `ROADMAP.md` (project status, what we have, steps, future releases),
  `stock-firmware.md`, `stock-firmware-extras.md`, `global-ports.md`,
  `global-ports-customs.md`, `gsi.md`, `custom-roms.md`, `linux.md`,
  `kernels.md`, `recovery-tools.md`, `modules-and-fixes.md`, `LINKS.md`,
  `WORKING.md`, `CHANGELOG.md`, `PROMPT.md` (this file).
- **Deduplication rule (Dec 9, 2026):** an entry lives in full in ONE
  file; other files that cover the same item carry a short pointer
  (summary + link to the canonical section), not a second full copy.
  Count each entry once in the `README.md` status table.
- When the 4PDA sweep advances (all 92 pages read Dec 6, 2026; the only
  remaining gap is two spoiler sets that could not be expanded in the
  browser — st=1520 #1528 Repack/Official build links and #1536 TB320FC
  file list), record new coverage in `README.md` and fold new findings
  in through steps 1–7 above.
