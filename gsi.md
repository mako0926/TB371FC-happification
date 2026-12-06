# Treble GSIs (Generic System Images)

The custom-Android route for the TB371FC: prebuilt Treble GSIs flashed over
the stock vendor. **No device-specific LineageOS exists** for this tablet.
GSIs are the agreed shape of Marko's (paused) custom-OS project.

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

## How GSIs are installed (reported methods)

### Fastboot method (XDA p.46 instructions, cited across the thread)

```
fastboot delete-logical-partition product
fastboot erase system
fastboot flash vbmeta --disable-verity --disable-verification vbmeta.img   # blank vbmeta
fastboot flash system <gsi>.img
fastboot -w
fastboot reboot
```

- Unlocked bootloader required. A blank `vbmeta.img` (256-byte) is used.
- Lycurgus variant (4PDA st=820): `adb reboot fastbootd`, flash
  `product`/`system_ext` placebo.img (328 KB), flash vbmeta as above, flash
  system, `fastboot -w` — worked for him, failed 1/6 for another user.
- GSI install instruction in the 4PDA header:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=128989121
  (post ID 128989121, cited in sources).

### DSU Sideloader (recommended safe test route)

- DSU (Dynamic System Updates) lets a GSI run alongside stock without
  flashing it — stock stays intact. Recommended by polipan and others for
  testing; DSU Sideloader + root suggested as the safe GSI test.
- **Critical DSU-only finding (Leo, XDA p.62):** the pen command
  `echo '1,1' > /proc/support_pen` works **only in DSU mode** — the same
  GSI flashed via fastboot/TWRP, and the command suddenly doesn't work.
- polipan tested **~50 GSIs** and kept only a microG GSI in DSU + stock
  via ADB — "two ROMs both work".

## Known GSI limitations (apply to most GSIs on this tablet)

- **Only 2 of 4 speakers by default** on ported/GSI ROMs (stock-based
  builds get 4). A fix now exists — see `modules-and-fixes.md`
  (TB371FC_TFA_Profile_Fix, qianxu, confirmed by Dimonneori).
- **Pen:** no native pen support on most GSIs; the `/proc/support_pen`
  trick (above) works in DSU only; polipan's Magisk module
  `magisk-tb371fc-stylus.zip` (3.4 KB) makes it persist on stock 16.0.474
  and Evolution X 10.7 via DSU. Pen button fails in note-taking apps.
- **Keyboard:** no Lenovo pen/keyboard support on LineageOS GSI (siamese007);
  magnetic keyboard function keys partly dead.
- **Camera:** unresolved on GSIs (LineageOS 21: 2 speakers + camera
  unresolved).
- **Bank apps** may refuse (system-manipulation detection).
- **USB-C video-out / mirroring does not work** on GSI (Reported).
- **USB-audio OTG DAC volume 2–3× too low** on Android 16 GSIs (Lenovo
  drivers suspected; UAPP/HiBy exclusive mode gives full volume but it
  does not persist after exiting the player).
- **GSI sound worse than stock**, "chipmunk" error on calls reported once.
- Some apps not fullscreen on GSI (fix in developer options, Reported).

---

## 1. LineageOS GSI — AndyYan / MisterZtr

- **Version:** LineageOS 21 (Android 14); LineageOS 22.2 (release 20251010);
  LineageOS 23.0 microG (Jan 2026); LineageOS 24.0 build 261008 (won't boot)
- **Source / author:** AndyYan (SourceForge, 20240918 build); MisterZtr
  (GitHub releases, 20251010); Leo (WiP, screenshot-only).
- **Link:** https://github.com/MisterZtr/LineageOS_gsi/releases (given
  verbatim). Release 20251010 files (choose ONE only):
  `LineageOS-22.2-20251010-GAPPS-EROFS-GSI.7z` (1.2 GB),
  `GAPPS-EXT4-GSI.7z` (1.0 GB), `VANILLA-EXT4-GSI.7z` (0.8 GB) —
  VANILLA = no Google services (clean, as developers intended), GAPPS =
  with Google services. Older build:
  `lineage-21.0-20240918-UNOFFICIAL-arm64_bgN-signed.img.gz` (AndyYan,
  SourceForge — no URL in sources).
- **What it is / for:** The recommended GSI route (generic LineageOS);
  polipan's recommended route after two months of testing; December microG
  variant via DSU "even better".
- **Works (Reported):** LineageOS 21 works well (Lycurgus); LineageOS A15
  works well (polipan); better performance/customisation, multilanguage,
  cleaner/slimmer UI; LineageOS 23.0 microG "works well" (Jan 2026).
- **Doesn't work (Reported):** NO pen/keyboard support; some bank apps may
  refuse; 2 speakers + camera unresolved (LOS 21); stylus on GSI not
  working even with module in Oct 2025 (log: `[NVT-ts]
  nvt_support_pen_set_nfc... The pen no connect`); polipan's LineageOS
  24.0 build 261008 **won't boot**; Leo's WiP LineageOS is screenshot-only,
  no zip/link.
- **Date seen:** Sep 2024 – Jan 2026.

## 2. Evolution X GSI — polipan's pick

- **Version:** Evolution X Android 15 v10.07; Android 16 v11.11; v11.1 (A16);
  v11.4
- **Source / author:** Evolution X (Treble GSI); polipan (main tester).
- **Link:** No direct download URL in the saved sources — find via the
  Evolution X Treble GSI releases (not linked in sources; do not guess).
- **What it is / for:** polipan's preferred GSI (Android 15 v10.07 and
  Android 16 v11.11).
- **Works (Reported):** Evolution X v11.1 A16 DSU works well; Wi-Fi/BT/
  Pen Plus work; Evolution X 10.7 GSI via DSU — stylus works perfectly
  with polipan's Magisk module, persists.
- **Doesn't work (Reported):** Brightness a little low; no double-tap to
  wake; idle drain ~50% battery in a day in airplane mode in a bag
  (~5,000 mAh), launcher highest at 2% — no solution.
- **Date seen:** 2025–2026.

## 3. crDroid GSI

- **Version:** crDroid 13 (Android 13); crDroid 11 (Android 15, ported by
  Note4_unlock)
- **Source / author:** crDroid (Treble GSI); Note4_unlock (ported crDroid 11).
- **Link:** No direct download URL in the saved sources.
- **What it is / for:** Treble GSI; crDroid 13 was an early GSI test.
- **Works (Reported):** crDroid 13 via **DSU works excellently** (4PDA
  st=820). crDroid GSI logs captured during the 4-speaker audio deep-dive.
- **Doesn't work (Reported):** crDroid 13 via **TWRP = bootloop**.
  Note4_unlock runs ported crDroid 11 (A15) — no download link in sources.
- **Date seen:** Oct 2024 – Oct 2025.

## 4. Infinity X GSI

- **Version:** Infinity X 3.2 (Android 16 QPR0); Infinity X v2.9 (A15)
- **Source / author:** Doze-off / ProjectInfinity-X (GitHub); Lycurgus
  (tester).
- **Link:** https://github.com/Doze-off/ProjectInfinity-X_gsi/releases
  (given verbatim in 4PDA st=1280).
- **What it is / for:** Treble GSI; Lycurgus settled on Infinity X 3.2 as
  his GSI of choice (Sep–Oct 2025).
- **Works (Reported):** Infinity X v2.9 A15 DSU brighter than Evolution X.
- **Doesn't work (Reported):** Some apps not fullscreen; USB audio broken
  (v2.9). Correct module operation guaranteed only with the specific APatch
  build `APatchLite_10765_10765-release-signed.apk` (6.35 MB). Video-driver
  module: delete `system.prop` inside it or bootloop.
- **Date seen:** Sep–Oct 2025.

## 5. E/OS GSI (microG)

- **Version:** E/OS 3.3 microG
- **Source / author:** E/OS (Treble GSI, de-Googled, microG); polipan.
- **Link:** No direct download URL in the saved sources.
- **What it is / for:** Google-free GSI with microG; polipan currently
  using it (Jan–Feb 2026) — "almost all Google apps work".
- **Works / doesn't work:** No specific bug list in the saved sources.
- **Date seen:** Jan–Feb 2026.

## 6. RestlessOS GSI (Android 17)

- **Version:** RestlessOS Android 17 Treble GSI
- **Source / author:** RestlessOS; polipan.
- **Link:** No direct download URL in the saved sources.
- **What it is / for:** Android 17 Treble GSI, newest Android tested.
- **Works (Reported):** Works in DSU mode; apps via Play Store / Aurora
  Store.
- **Doesn't work (Reported):** Incomplete (no detail in sources).
- **Date seen:** Sep–Nov 2026 (XDA p.71).

## 7. Other GSIs mentioned

| GSI | Notes | Status |
|---|---|---|
| AOSP GSI (Android 16) | Showed bootloader locked, DRM L1, HDCP 2.3 in Developer options — but polipan has no Netflix, so **unconfirmed, do NOT treat as verified L1**. | Unverified |
| Phhusson GSI | Listed in XDA p.37 GSI list (A13); "highest boot chance". No test report in sources. | Unverified |
| PxlMod / Immature / AndyYan OSS (A13) | Listed in XDA p.37 GSI list; Lineage/crDroid most reliable. No test reports in sources. | Unverified |
| LineageOS 20 (A13) | Listed in XDA p.37 GSI list. No test report in sources. | Unverified |
| Generic Android 15 GSI | Flashed on ZUI 16 / A14 base via generic YTechB guide; one user stuck in fastboot, no specific GSI named. | Reported (failure) |
| lunaris 3.12 | Does NOT launch on Android 16 (4PDA st=1740). | Reported |
| Generic A14 GSI (LineageOS, siamese007) | Better performance/customisation, multilanguage; NO pen/keyboard; bank apps may refuse. | Reported |

## GSI audio — the 4-speaker problem (background)

The deepest GSI investigation in the sweep. Stock/global: stereo switches
to the top 2 speakers by orientation; quad content plays all 4 (Dolby shown
disabled). On GSI: `tinymix` control 3730 `TFA9894_CHAN_SELECTOR` is −1
vs OEM 1 (rotation trigger: horizontal 1, vertical −1); the HAL thinks the
GSI device is a phone, starts in portrait, does not set rotation/4-speaker
params; only one mixer path active. Dolby on GSI: one flag in
`audio.primary.kona.so`; `libspkr_tfa.so` absent; Dolby has a per-device
digital key and cannot simply be ported; Magisk Dolby modules "does not
work". Key diagnosis (4PDA st=1380): OEM Playback Channel Map0 = `1 2 8 9`,
GSI Map0 = `1 2 0 0` while Map11 = `1 2 8 9` — the 4-channel mapping lands
on the wrong mixer control under GSI. **The fix is in
`modules-and-fixes.md` (TFA Profile fix, Oct 2026).** Before that fix, the
Oct 2025 consensus was "NO working GSI speaker fix" and "forget it,
chances zero" (PointStable).
