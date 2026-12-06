# Global ports & ported / custom stock-based ROMs

Ports of another device's global firmware onto the TB371FC, and custom builds
based on stock ZUI. **There is no original Lenovo global ROM for the TB371FC
— every "global" here is a port**, usually from the TB-Q706F (Tab P12 Pro,
a different model — repeatedly conflated in the forums).

**Labels:** `Verified` / `Reported` / `Unverified` — see README.md.

---

## 1. TB-Q706F global port — Bunnies / whistlerw (v1.0–1.5.4)

- **Version:** v1.0, 1.2, 1.4, 1.5, 1.5.2, 1.5.3 (UPDATE_ONLY), 1.5.4
  (Lite + Full, Oct 13, 2024)
- **Source / author:** Bunnies / whistlerw (4PDA + XDA).
- **Link:** http://tb371fc.freemyip.com/tb371/q706f_port/ (given verbatim in
  sources). Google Drive alternative folder ID
  `1D8B4KJnFv3AavELwdyPIB14bN9xsogDO` (full URL not in sources — do not
  guess it). 4PDA post:
  https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=132737943
  (post ID 132737943, cited in sources). Install doc
  `tb371fc++to++q706f-11.doc` (80.5 KB) attached in 4PDA st=940.
- **What it is / for:** Port of the TB-Q706F global ROM (Android 13) onto
  the TB371FC. Full installs to both slots, any firmware; Lite is NOT for
  ZUI or 1.5.2 (Sep 26/29) — use Full. v1.5.3 UPDATE_ONLY is a fix pack,
  flash ONLY if 1.5.2 from Sep 29 is installed — not a separate firmware.
- **Works (Reported):** v1.5 installed as an update over 1.4; face unlock
  fixed (1.5.3/1.5.4); Files app added; GCam 8.8 replaces stock camera;
  AP500U full support (1.5.4); Hi-Fi; 30 volume steps; GPU drivers updated;
  security patch Aug 5, 2024; dock app pinning (port advantage over stock);
  stylus works (`.Guantanamera`); Bunnies: "works stably".
- **Doesn't work (Reported):** Sound unfinished — "just stereo", no
  Dolby/Atmos, "sounds like from a can"; Dolby UI present but does not
  work; not all speakers always. QS shade ("shtorka") settings editor works
  in 1.0, **broken in 1.2, 1.4, 1.5** (empty after pressing "pencil").
  Bunnies' Dolby Atmos patch blocks shade editing / crashes System UI.
  1.5 has a 5 GHz Wi-Fi config bug (vendor update promised "tomorrow").
  1.4 → 1.5 without wipe breaks Google Keyboard (fix: update it in Play
  Market). ZUI 16 settings crashes on the port (Privacy → Permissions,
  Default apps, installer errors — suspected russification module / Google
  update). Reports conflict: papa.top "slow/laggy", AnTuTu ~780k, camera
  asks reboot, one untranslated Safety item, flash hangs after `super`
  until manual bootloader reboot. Port is on A13 — Bunnies sees no point
  revisiting sound. 3DMark FPS 10–12 mentioned in passing. TB-Q706F port =
  cyclic reboot after logo for one user. **L1 will NOT work; OTA does NOT
  work.**
- **Warnings:** **1.5.2 update bricked tablets** — black screen + blinking
  backlight, PC not detecting; corrupted/empty slot A primary bootloaders;
  Bunnies temporarily **removed** the firmware after the second case. Do
  NOT update to 1.5.2 (see README safety). Flash in fastbootd, NOT manually
  entered bootloader (hangs). After flashing over Chinese ZUI and WITHOUT
  rebooting, WIPE DATA is mandatory. Switching stock ↔ port needs a wipe
  before AND after flashing. Kernel BPF/genfscon blocks a true global build
  — without kernel sources, little chance (Bunnies/PointStable).
- **Date seen:** Sep–Nov 2024.

## 2. TB-Q706F global port v03 — AllexBast (deleted)

- **Version:** `TB371FC_Port_Q706F_ROW_v03.7z`
- **Source / author:** AllexBast.
- **Link:** No live link in sources — AllexBast **deleted v03 because it had
  bugs**; replacement is the Bunnies/whistlerw version above (Drive folder
  "tb371", ID `1D8B4KJnFv3AavELwdyPIB14bN9xsogDO`).
- **What it is / for:** Earlier Q706F global port.
- **Works / doesn't work (Reported):** Flash via fastboot as 440, ignore
  error on launch; L1 will NOT work, OTA does NOT work, no sources.
- **Date seen:** Feb–May 2025.

## 3. Ported global ROM — Note4_unlock

- **Version:** Ported global ROM (no version number in sources)
- **Source / author:** Note4_unlock (XDA).
- **Link:** https://wdfiles.ru/4QQCf (given verbatim). A second wdfiles link
  https://wdfiles.ru/mjYv appears in XDA p.37 for the same author's port —
  treat as a separate, unverified link.
- **What it is / for:** Ported global ROM; needs 664 stock first, unlocked
  bootloader, USB debugging; GPU/sound optimisation, RW, all languages.
- **Works (Reported):** None confirmed.
- **Doesn't work (Reported):** 144 Hz does NOT work; stylus/keyboard
  unchecked; one user (Brinat) got a **dark screen, worse than bootloop,
  bootloader screen invisible** — no fix on the page. TradingView
  Chinese-only. Magnetic keyboard white screen in Office apps, no answer.
- **Date seen:** Jul 2024.

## 4. Bunnies port TB371FC_ROW_PORT_12.6 (= q706f with root)

- **Version:** `TB371FC_ROW_PORT_12.6`
- **Source / author:** Bunnies; discussed by papa.top / whistlerw.
- **Link:** Google Drive folder ID `1f11rH4zMFigfyAlqbeScNFF_NoVCje1W`
  (full URL: https://drive.google.com/drive/folders/1f11rH4zMFigfyAlqbeScNFF_NoVCje1W?usp=sharing
  — given verbatim in 4PDA st=460/st=280).
- **What it is / for:** Identified on the page as **q706f, only with root**
  (papa.top). Installed from 306 russified, unlocked, in ~10 minutes per
  Tom's instructions.
- **Works (Reported):** Installed OK, looks as in Tom's screenshot.
- **Doesn't work (Reported):** A 682 MB update arrived but will not install,
  even forced — "not critical". Whether the update installs on plain q706f
  (which has an error on launch) or needs a custom build — unanswered.
- **Date seen:** Sep 2024.

## 5. AllexBast's custom firmware (super-modified)

- **Version:** AllexBast custom (no version number in sources)
- **Source / author:** AllexBast (4PDA).
- **Link:** No link in saved sources.
- **What it is / for:** Custom firmware based on stock; `super` partition
  modified, all its partitions in slot A zeroed, `vbmeta` patched.
- **Works (Reported):** Wi-Fi 6 works (biglake). Stylus unconfirmed.
- **Doesn't work (Reported):** OTA **only downloads** — an update is
  excluded, otherwise the tablet would turn into a brick. Tom asked that
  this nuance be added to AllexBast's post.
- **Warnings:** Do NOT apply an OTA update on this firmware.
- **Date seen:** Jul 2024.

## 6. dsafrrot's custom (full dump, non-Magisk root)

- **Version:** dsafrrot custom (no version number in sources)
- **Source / author:** dsafrrot (4PDA); author later **banned**.
- **Link:** No link in saved sources.
- **What it is / for:** Full dump of ALL partitions, differing from stock
  only by an added patched boot; root is NOT Magisk-based.
- **Works (Reported):** Update arrived despite "doesn't update" claim;
  people updated seemingly without consequences.
- **Warnings:** Summary only, not a guide — author banned, contact via PM
  only in the original thread.
- **Date seen:** Oct 2024.

## 7. "First custom" on stock 15.0.664 (APatch)

- **Version:** "First custom" — stock 15.0.664 + APatch root, no Chinese
  apps, with localisation; plus a clean stock 664 variant without root/Russian.
- **Source / author:** 4PDA header (dsafrrot post #130749475, cited).
- **Link:** https://4pda.to/forum/index.php?showtopic=1086877&view=findpost&p=130749475
  (post ID 130749475, cited in sources — verify before use).
- **What it is / for:** First custom ROM on the latest stock 15.0.664.
- **Works / doesn't work:** No test reports in the saved sources.
  Slavik_69RUS asked what is special about this firmware such that, with
  the same manipulations, everything works immediately in it — unanswered.
- **Date seen:** Header entry, current as of Nov 2, 2026.

## 8. 15.0.664_RUS_root_apatch_clean

- **Version:** `15.0.664_RUS_root_apatch_clean`
- **Source / author:** 4PDA (attributed to AllexBast by whistlerw; Bunnies
  confirms it is NOT his port).
- **Link:** Yandex Disk re-upload listed in 4PDA st=1680 (no URL in
  sources). No direct link in saved sources.
- **What it is / for:** Stock 664 with patched boot for APatch + Russian
  localisation modules (see `modules-and-fixes.md`).
- **Works (Reported):** Flashed on top of a 70mai-store firmware with
  unlocked bootloader — "everything works great, no reason to panic"
  (predatorsk). Pseudoglobal 306 → latest 664 using 664 `boot.img` after
  updates — works normally (user95123).
- **Doesn't work (Reported):** Suspected of polluting slot A (Bunnies,
  Jul 5, 2024 build). The name misled users into thinking Russian was
  built in — it is NOT; APatch modules are still required.
- **Date seen:** Jul–Oct 2024.

## 9. Pseudo-global 306 (seller firmware)

- **Version:** 15.0.306 "pseudo-global" / "fake global"
- **Source / author:** Seller-installed; discussed across XDA + 4PDA.
- **Link:** No link — this is the firmware tablets arrive with from
  sellers.
- **What it is / for:** Modified Chinese ROM presented as global; the
  starting point most users upgrade from.
- **Works (Reported):** Stylus works; UI poorly translated; some apps
  work.
- **Doesn't work (Reported):** No OTA updates; Widevine L3; Netflix won't
  open / SD only; apps not Play-certified; Play Market disappeared for one
  user (Magisk install, no connection; wipe/reinstall still no connection —
  unresolved); Google-related function fails on three official firmwares
  for one user but works on a custom firmware (unresolved).
- **Warnings:** 306 is Chinese firmware with an unlocked bootloader, not a
  real global ROM. Native 306/405 sit initially only in slot A.
- **Date seen:** 2024 throughout.
