# Global ports — custom stock-based builds

**Last verified: 2026-12-06**

*Companion to [global-ports.md](global-ports.md) — the custom stock-based builds: AllexBast, dsafrrot, First custom, 664_RUS, pseudo-global 306, and DSU GSIs from stock ZUI.*

## 7. AllexBast's custom firmware (super-modified) 🟡 REPORTED

 (super-modified) 🟡 REPORTED

- **Version:** AllexBast custom (no version number in sources).
  **Post date:** Jul 2024.
- **What it is:** Custom firmware based on stock; `super` partition
  modified, all its partitions in slot A zeroed, `vbmeta` patched.
- **Works (Reported):** Wi-Fi 6 works (biglake). Stylus unconfirmed.
- **Doesn't work (Reported):** OTA **only downloads** — an update is
  excluded, otherwise the tablet would turn into a brick. Tom asked that
  this nuance be added to AllexBast's post.
- **Warnings:** Do NOT apply an OTA update on this firmware.
- **Link:** No link in saved sources.

## 8. dsafrrot's custom (full dump, non-Magisk root) 🟡 REPORTED

- **Version:** dsafrrot custom (no version number in sources).
  **Post date:** Oct 2024.
- **What it is:** Full dump of ALL partitions, differing from stock only
  by an added patched boot; root is NOT Magisk-based.
- **Works (Reported):** Update arrived despite "doesn't update" claim;
  people updated seemingly without consequences.
- **Doesn't work (Reported, 4PDA st=100, #111–117, Jun 2024):** no Google
  Play / no Google sign-in out of the box; dsafrrot points to a header
  script that removes apps and installs Google Play, but scorpid reports
  there is no such link in the header (#115) — dsafrrot then points to
  Lexisas22's discussion post:
  [4PDA post #127074129](https://4pda.to/forum/index.php?showtopic=1073502&view=findpost&p=127074129).
- **Warnings:** Summary only, not a guide — author banned, contact via PM
  only in the original thread.
- **Link:** No link in saved sources.

## 9. "First custom" on stock 15.0.664 (APatch) 🟡 REPORTED

Covered in full in [`custom-roms.md` §8](custom-roms.md) — same build,
same 🟡 label. Summary: stock 15.0.664 + APatch root, no Chinese apps,
with localisation; flashes both A/B slots via `Flashall.bat`, APatch
code `xiaoxin2023`, no OTA. The Drive file linked in the post now
returns 404 (Dec 6, 2026). Unresolved conflict: two users report no
APatch/no Russian after flashing; the author insists it is present but
hidden.

## 10. 15.0.664_RUS_root_apatch_clean 🟡 REPORTED

- **Version:** `15.0.664_RUS_root_apatch_clean`. **Post date:** Jul–Oct 2024.
- **What it is:** Stock 664 with patched boot for APatch + Russian
  localisation modules (see `modules-and-fixes.md`).
- **Works (Reported):** Flashed on top of a 70mai-store firmware with
  unlocked bootloader — "everything works great, no reason to panic"
  (predatorsk). Pseudoglobal 306 → latest 664 using 664 `boot.img` after
  updates — works normally (user95123).
- **Doesn't work (Reported):** Suspected of polluting slot A (Bunnies,
  Jul 5, 2024 build). The name misled users into thinking Russian was
  built in — it is NOT; APatch modules are still required.
- **Link:** Yandex Disk re-upload listed in 4PDA st=1680 (no URL in
  sources). No direct link in saved sources.

## 11. Pseudo-global 306 (seller firmware) 🟡 REPORTED

- **Version:** 15.0.306 "pseudo-global" / "fake global". **Post date:**
  2024 throughout.
- **What it is:** Modified Chinese ROM presented as global; the starting
  point most users upgrade from.
- **Works (Reported):** Stylus works; UI poorly translated; some apps work.
- **Doesn't work (Reported):** No OTA updates; Widevine L3; Netflix won't
  open / SD only; apps not Play-certified; Play Market disappeared for one
  user (Magisk install, no connection; wipe/reinstall still no connection —
  unresolved); Google-related function fails on three official firmwares
  for one user but works on a custom firmware (unresolved).
- **Warnings:** 306 is Chinese firmware with an unlocked bootloader, not a
  real global ROM. Native 306/405 sit initially only in slot A.
- **Link:** No link — this is the firmware tablets arrive with from sellers.

## DSU GSIs from stock ZUI Developer options 🟡 REPORTED

Covered in full in [`gsi.md`](gsi.md) (install methods, DSU Sideloader).
Summary: stock ZUI Developer options offer DSU GSIs — Android 15 AOSP
with/without GApps, and Android 16 by Feb 2025. Two systems run
simultaneously, switchable via the notification shade; you cannot
choose which system launches at boot. GSI speakers: only 2 of 4 work
by default (TFA fix exists — see `gsi.md` §8).

## What could NOT be verified

- Whether the Q706F port really gives 4 speakers (reports conflict — §1).
- Whether ZUI 17.0.313 beta boots at all (reports conflict — §5).
- The freemyip port download host (HEAD unreachable twice, Dec 6, 2026).
- A direct download URL for the ZUI 17 port (Drive folder ID only).
