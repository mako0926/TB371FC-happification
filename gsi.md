# Treble GSIs (Generic System Images)

Last verified: 2026-12-09. Device: Lenovo Xiaoxin Pad Pro 12.7 2023
(TB371FC, Snapdragon 870, bootloader unlocked, Widevine L1 already lost).
No device-specific LineageOS exists from the community — GSIs are the
agreed shape of the custom-OS project, and our own GSI build (Lineage
Improved v1, §0 below) is the current work. Cross-checked against
`~/workspace/tb371fc-linux-analysis/RESOURCES.md` and `ANALYSIS.md`.

**Status labels:** ✅ WORKING = author's own device test or multiple
independent confirmations. 🟡 REPORTED = one or more users say it works,
not independently verified. ⚪ UNVERIFIED = claimed, no test evidence, or
reports conflict. 🔴 BROKEN / DEAD = reported not working, or link dead.

> ⚠️ **Safety first:** unlocked bootloader required. **Relock is
> impossible** (command disabled; forcing it has hard-bricked a device and
> permanently broken the rotation sensor). Unlock already cost Widevine L1
> (Netflix/Prime SD only) — no GSI restores it. **Back up
> persist/super/boot/recovery before flashing anything**; wrong `abl` is
> the hardest brick. ZUI 15.0.440 is the proven rescue firmware (QFIL/EDL).

## Install methods

### Fastboot flash 🟡 REPORTED

XDA p.46 instructions (siamese007, Sep 2024), cited across the 4PDA
thread; 4PDA GSI instruction post p=128989121 (see link table). Blank
256-byte `vbmeta.img`, `--disable-verity --disable-verification`, erase
system, flash GSI, `fastboot -w`. Lycurgus variant (4PDA st=820): flash
`product`/`system_ext` placebo.img (328 KB) first — worked for him,
failed 1/6 for another user. Read Dec 5–6, 2026.

### DSU Sideloader — recommended safe test route 🟡 REPORTED

DSU runs a GSI alongside stock without flashing it; stock stays intact.
Recommended by polipan and others. polipan tested ~50 GSIs and kept only
a microG GSI in DSU + stock via ADB — "two ROMs both work" (4PDA
st=1260, Jan–Feb 2026; XDA p.64). **Stock ZUI itself offers DSU GSIs:**
in Developer options, "DSU Sideloader" downloads AOSP A15 (and A16,
added later) with/without GApps straight from the internet; two systems
run side by side, switchable via the notification shade — but you
**cannot choose which system boots at startup** (ShumAleks / changing,
4PDA st=1120, Feb 6, 2025; read Dec 6, 2026).

**Dec 7, 2026, our DSU test:** LineageOS 22.2 (MisterZtr 20260105,
VANILLA-EXT4) booted in DSU on Marko's tablet. Keyboard and Wi-Fi work.
**All refresh rates 60/120/144 Hz work** — the vendor HWC reports all
modes to the GSI, so the v1 RRO only has to lift the framework cap.
Speakers are the most likely failure on the first v1 DSU. The DSU
persisted across reboots — discard it explicitly to return to clean
stock ZUI before the v1 DSU.

### Pen command — DSU-only 🟡 REPORTED

`echo '1,1' > /proc/support_pen` (Termux, as root) enables the pen on a
GSI **only in DSU mode** — the same GSI flashed via fastboot/TWRP and the
command stops working (Leo, XDA p.62, Aug–Oct 2025). Pen button fails in
note-taking apps. Full detail, including polipan's Magisk module and the
v1 stylus service: see `modules-and-fixes.md` §2.

## 0. Lineage Improved v1 — our GSI build 🔧 OUR BUILD

- **Version:** v1 (Dec 9, 2026). Base: MisterZtr **LineageOS 22.2 GSI**,
  build 20260105, Android 15 QPR2, December 2025 security patch, arm64 AB,
  GAPPS EXT4. The v1 package reuses the r3 system image byte-for-byte.
- **What it is:** a minimalist LineageOS 22.2 GSI + a curated, tested
  layer — no from-source merge, no AOSP build, no Chinese bloat, no
  duplicate apps, no preinstalled manga reader. Play Services and Play
  Store only (the `bgN` base integrates them; no extra GApps). One
  Magisk module (`tb371fc-hw-1.1.zip`): a stylus service that writes
  `1,1` to `/proc/support_pen` once after boot, and static refresh-rate
  RROs (framework default 120 Hz, peak 144 Hz, both Settings switches
  enabled). Debloat removed only Stk, SimAppDialog,
  CellBroadcastLegacyApp, BasicDreams and EasterEgg. Image: 3,877,015,552
  bytes, SHA-256 `641aedd5…5589ab5`; ROM zip SHA-256
  `0b90786e…3ed1a`. 23 files + manifest; `./verify-manifest.sh` passes
  23/23.
- **Audited READY (Dec 9, 2026):** two independent audits (Muse + a
  second agent) both returned **0 critical errors** — Drive MD5s 35/35
  match, manifest 23/23, split rejoins match, ROM zip clean, fit-check
  blocker fixed and stub-tested, hex partition sizes fixed. Only
  cosmetic notes (a few "r5" labels in echo lines where v1 is meant).
- **Status: DSU validation on the tablet is the gate.** Permanent flash
  is NOT safe until DSU checks pass (boot, Play sign-in, app installs,
  pen pressure/hover after reboot, 4 speakers, 60/120/144 Hz, gestures,
  reader/notes apps, battery). Then one troubleshooting pass only.
  Speakers are the most likely first-DSU failure. Play Integrity
  STRONG/DEVICE is expected to fail — informational only, not the bar.
- **Download:** [Drive folder — TB371FC Lineage Improved v1](https://drive.google.com/drive/folders/1j-0NsdzrspecqlydWa_vuwX6WrSvS1VM)
  (35 files: docs/scripts/module/vbmeta/Magisk, image parts, `.img.xz`
  parts, ROM-zip parts; shared by link, Dec 9, 2026).
- **Date seen:** Dec 9, 2026.

## Known GSI limitations (most GSIs)

- **Speakers:** see conflict box below — 2 of 4 by default before Oct
  2026; fix now exists (see section 8).
- **Camera:** unresolved on GSIs (LineageOS 21: camera unresolved).
- **Keyboard:** no Lenovo pen/keyboard support on LineageOS GSI
  (siamese007); magnetic keyboard function keys partly dead.
- **Bank apps** may refuse (system-manipulation detection).
- **USB-C video-out / mirroring does not work** on GSI (Dsmo23).
- **USB-audio OTG DAC volume 2–3× too low** on Android 16 GSIs (Lenovo
  drivers suspected; UAPP/HiBy exclusive mode gives full volume but does
  not persist after exiting the player).
- **GSI sound worse than stock**; one "chipmunk" error on calls.
- Some apps not fullscreen on GSI (fix in Developer options).
- Face Unlock does not work; Widevine L1 does not work (4PDA GSI
  instruction post, p=128989121).

## 1. LineageOS GSI — AndyYan / MisterZtr 🟡 REPORTED

- **Versions:** LineageOS 21 (Android 14, AndyYan build 20240918);
  LineageOS 22.2 (release 20251010, MisterZtr); LineageOS 23.0 microG
  (Jan 2026); LineageOS 24.0 build 261008 — **won't boot** (polipan).
- **Works:** LOS 21 works well (Lycurgus); LOS A15 works well (polipan);
  better performance/customisation, multilanguage, cleaner UI; LOS 23.0
  microG "works well" (Jan 2026). polipan's recommended route after two
  months of testing; December microG variant via DSU "even better".
- **Doesn't work:** NO pen/keyboard support; some bank apps may refuse;
  2 speakers + camera unresolved (LOS 21); stylus not working even with
  module in Oct 2025 (log: `[NVT-ts] nvt_support_pen_set_nfc... The pen
  no connect`); Leo's WiP LineageOS is screenshot-only, no zip/link.
- **Date seen:** Sep 2024 – Jan 2026; read Dec 5–6, 2026.

## 2. LineageOS by V L A D S. ⚪ UNVERIFIED

- **Version:** LineageOS, version not stated.
- **What:** A LineageOS build by V L A D S. (GitHub mentioned in words
  only — **no GitHub URL visible in the source posts**, do not guess).
- **Reports (4PDA st=1120, Feb 2–5, 2025; read Dec 6, 2026):**
  papa.top says ask Vlad, he uses it. ayosxmo (Feb 3, 2025) copied the
  launcher manually into the system folder without a module — it hangs
  on loading/boot; whether it fails after flashing or after installing
  config was never answered. iSailren asked whether 4 speakers work in
  it — **no answer on the page**.
- **Why ⚪:** no version, no link, no confirmed working install; the only
  concrete report is a boot hang. Do not treat as a usable build.

## 3. Evolution X GSI — polipan's pick 🟡 REPORTED

- **Versions:** Android 15 v10.07; Android 16 v11.11; v11.1 (A16); v11.4.
- **Works:** v11.1 A16 DSU works well; Wi-Fi/BT/Pen Plus work; 10.7 GSI
  via DSU — stylus works perfectly with polipan's Magisk module,
  persists.
- **Doesn't work:** brightness a little low; no double-tap to wake;
  idle drain ~50% battery in a day in airplane mode in a bag
  (~5,000 mAh), launcher highest at 2% — no solution (Lyppded, Dec 2024).
- **Date seen:** 2025–2026; read Dec 5–6, 2026. **No direct download URL
  in the saved sources** — find via Evolution X Treble GSI releases; do
  not guess a URL.

## 4. crDroid GSI 🟡 REPORTED

- **Versions:** crDroid 13 (Android 13); crDroid 11 (Android 15, ported
  by Note4_unlock).
- **Works:** crDroid 13 via **DSU works excellently** (4PDA st=820).
  crDroid GSI logs captured during the 4-speaker audio deep-dive.
- **Doesn't work:** crDroid 13 via **TWRP = bootloop**. Note4_unlock
  runs ported crDroid 11 (A15) — no download link in sources.
- **Date seen:** Oct 2024 – Oct 2025; read Dec 5–6, 2026.

## 5. Infinity X GSI 🟡 REPORTED

- **Versions:** Infinity X 3.2 (Android 16 QPR0); v2.9 (A15).
- **Source:** Doze-off / ProjectInfinity-X (GitHub); Lycurgus settled on
  3.2 as his GSI of choice (Sep–Oct 2025).
- **Works:** v2.9 A15 DSU brighter than Evolution X.
- **Doesn't work:** some apps not fullscreen; USB audio broken (v2.9).
  Correct module operation guaranteed only with the specific APatch build
  `APatchLite_10765_10765-release-signed.apk` (6.35 MB). Video-driver
  module: delete `system.prop` inside it or bootloop.
- **Date seen:** Sep–Oct 2025; read Dec 5–6, 2026.

## 6. E/OS GSI (microG) 🟡 REPORTED

- **Version:** E/OS 3.3 microG. Google-free GSI; polipan using it
  (Jan–Feb 2026) — "almost all Google apps work". No specific bug list in
  the saved sources. No direct download URL in sources. Read Dec 5–6, 2026.

## 7. RestlessOS GSI (Android 17) 🟡 REPORTED

- **Version:** RestlessOS Android 17 Treble GSI. Works in DSU mode;
  apps via Play Store / Aurora Store. "Incomplete" — no detail in
  sources. No direct download URL in sources. XDA p.71, Sep–Nov 2026;
  read Dec 6, 2026.

## 8. The 4-speaker problem — conflict, resolved by date ✅ WORKING (fix)

**Side A — 2 speakers on GSIs (Feb 2025):** papa.top (4PDA st=1120,
Feb 4–5, 2025): "on global firmware 4 speakers work, do not mislead
users… as far as I know, in all GSIs for our device only 2 speakers
work." iSailren's question whether V L A D S.'s LineageOS has 4
speakers went unanswered. This was the consensus through Oct 2025
("NO working GSI speaker fix", "forget it, chances zero" — PointStable).

**Side B — the fix (Oct 2026):** root cause found (4PDA st=1380): OEM
Playback Channel Map0 = `1 2 8 9`, GSI Map0 = `1 2 0 0` while Map11 =
`1 2 8 9` — the 4-channel mapping lands on the wrong mixer control;
`tinymix` control 3730 `TFA9894_CHAN_SELECTOR` is −1 vs OEM 1; the HAL
treats the GSI device as a phone. Fix: in
`/vendor/etc/mixer_paths_qrd.xml` (~line 2760) add
`<ctl name="TFA Profile" value="voice_nonRotation" />`. Magisk module
`TB371FC_TFA_Profile_Fix.zip` (9.84 KB) — **verified on GSI + ZuxOS,
confirmed by Dimonneori** (4PDA st=1740, Jul–Sep 2026; read Dec 6, 2026).

**Resolution:** both sides are true at their dates. Before Oct 2026,
GSIs had 2 speakers; after the TFA Profile fix, all 4 work. Dolby Atmos
still cannot simply be ported (per-device digital key; Magisk Dolby
modules "does not work").

Full detail — the module, the deeper root cause (ZUI's custom
AudioService in `services.jar` + `audio.primary.kona.so` HAL + Dolby),
and what does NOT work — is in `modules-and-fixes.md` §1. The speaker
fix is deliberately **not** included in Lineage Improved v1 (§0 above):
all four speakers have not yet been heard with it on Marko's tablet,
so it stays out until the DSU validation proves it.

## 9. Other GSIs mentioned

| GSI | Notes | Status |
|---|---|---|
| AOSP GSI (Android 16, stock DSU) | Showed bootloader locked, DRM L1, HDCP 2.3 in Developer options — but polipan has no Netflix, so **unconfirmed, do NOT treat as verified L1** | ⚪ UNVERIFIED |
| Phhusson GSI | XDA p.37 GSI list (A13); "highest boot chance". No test report | ⚪ UNVERIFIED |
| PxlMod / Immature / AndyYan OSS (A13) | XDA p.37 list; Lineage/crDroid most reliable. No test reports | ⚪ UNVERIFIED |
| LineageOS 20 (A13) | XDA p.37 list. No test report | ⚪ UNVERIFIED |
| Generic Android 15 GSI | Flashed on ZUI 16 / A14 base via generic YTechB guide; one user stuck in fastboot, no specific GSI named | 🟡 REPORTED (failure) |
| lunaris 3.12 | Does NOT launch on Android 16 (4PDA st=1740) | 🔴 BROKEN / DEAD |
| Generic A14 GSI (LineageOS, siamese007) | Better performance/customisation, multilanguage; NO pen/keyboard; bank apps may refuse | 🟡 REPORTED |

## Link table

| Item | What it is | Link | Status | Date seen |
|---|---|---|---|---|
| MisterZtr LineageOS GSI releases | LOS 22.2 GSI downloads (choose ONE: GAPPS-EROFS 1.2 GB, GAPPS-EXT4 1.0 GB, VANILLA-EXT4 0.8 GB) | [MisterZtr/LineageOS_gsi releases](https://github.com/MisterZtr/LineageOS_gsi/releases) | ✅ live (200) | Dec 6, 2026 |
| ProjectInfinity-X GSI releases | Infinity X GSI downloads | [Doze-off/ProjectInfinity-X_gsi releases](https://github.com/Doze-off/ProjectInfinity-X_gsi/releases) | ✅ live (200) | Dec 6, 2026 |
| 4PDA GSI install instructions | GSI install post, p=128989121 (static builds, Face Unlock/L1 don't work, Treble app links) | [4PDA GSI instructions](https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=128989121) | ⚪ guarded — 403 to curl (Cloudflare); content read via device browser | Dec 6, 2026 |
| 4PDA st=1120 | DSU A15/A16 from Developer options; V L A D S. LineageOS; speakers dispute (papa.top) | [4PDA topic 1086877, st=1120](https://4pda.to/forum/index.php?showtopic=1086877&st=1120) | ⚪ guarded — Cloudflare-blocked to curl; read via device browser | Dec 6, 2026 |
| Treble app (ponces) | Recommended Treble app, linked from GSI instructions | [ponces/treble_app](https://github.com/ponces/treble_app) | 🔴 DEAD — 404 | Dec 6, 2026 |
| Treble-Static-Converter | Convert dynamic-partition GSIs to static | [coder-hhw/Treble-Static-Converter](https://github.com/coder-hhw/Treble-Static-Converter) | 🔴 DEAD — 404 | Dec 6, 2026 |
| Treble database | Project Treble GSI database | [treble.raphielscape.org](https://treble.raphielscape.org/) | ⚪ no response to HEAD (000); liveness not verified | Dec 6, 2026 |

**Not verified / not in sources:** no direct download URLs exist in the
saved sources for Evolution X, crDroid, E/OS or RestlessOS GSIs, nor for
the AndyYan SourceForge LOS 21 build. Do not guess URLs.
