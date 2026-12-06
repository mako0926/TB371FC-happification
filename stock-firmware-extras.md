# Stock firmware — extras & short references

**Last verified: 2026-12-06**

*Companion to [stock-firmware.md](stock-firmware.md) — other stock builds mentioned only briefly in the sources, stock boot images, and what could not be verified.*

## 7. Other stock builds mentioned (short references only)

 (short references only)

| Build | Notes | Status | Date seen |
|---|---|---|---|
| 15.0.306 ("pseudo-global") | Seller-installed modified CN ROM, unlocked; no OTA; Widevine L3; Netflix won't open / SD only; stylus works; UI poorly translated. Starting point for many upgrades. | 🟡 REPORTED | 2024 |
| 15.0.309 | Mentioned in XDA p.50 version list; polipan stuck in fastboot/QFIL after flashing. | 🟡 REPORTED | Oct–Nov 2024 |
| 15.0.442 | Only version one user could roll back to from 16.0.430. | 🟡 REPORTED | Sep 2024 |
| 15.0.490 | Language issues; 490 → 405 needs unlock. `boot_b.tgz` for 490 (boot_a caused Wi-Fi issue after Magisk root). | 🟡 REPORTED | 2024 |
| 15.0.543 / 545 / 575 / 573 | Incremental OTAs in the 440 → 490 → 573 → 575 chain; 575 scrolling pauses, 144 Hz drops to 120 Hz; 543 lost Nearby Share/Devices; 575 Magisk-patched boot.img broke Wi-Fi (must match firmware exactly). No download links in sources. | 🟡 REPORTED | 2024 |
| 15.0.644 | Full firmware occupying both slots (Bunnies); "not clean, same kind of memory dump"; only 306 and dsafrrot's dump were full-partition. Link in 4PDA post p=129064644 (cited, verify before use). | 🟡 REPORTED | Sep 2024 |
| 15.0.650 | OTA step before 430; "greatly improves PC mode with keyboard". No download link in sources. | 🟡 REPORTED | 2024 |
| 15.0.665 | Believed latest at one point, no OTA path from .430 seen. No link. | ⚪ UNVERIFIED | Sep 2024 |
| 15.0.154 | Early build (lolinet); 154 → 405 needs unlock or bootloop. | 🟡 REPORTED | Dec 2023 |

## Stock boot images (for rooting, version-matched only) ⚪ UNVERIFIED

- `stock_474_boot_b.bin` (96 MB) and `magisk_474_boot.img` (96 MB,
  mkwapis110, lightly tested) — see §1 table; the 4PDA attachment link is
  unreachable to HEAD checks.
- `ZUI16.0.430.boot.bin.7z` (26.3 MB, EDL, slot A, siamese007) — no URL in
  saved sources. Original boot images 543/575/650, 96 MB each — no
  instructions/checksums in sources.
- **Rule (Reported):** a Magisk-patched boot.img must match the exact
  firmware version **and** slot, or Wi-Fi breaks / bootloops follow.
  Patch the original boot **on the tablet itself** via Magisk/APatch —
  externally patched boot may cause constant reboots (papa.top, st=1140).

## What could NOT be verified

- Whether 16.0.443 restores L1, or the stylus works on 16.0.474 (reports
  conflict — see §1–2). Full URLs for the MediaFire 440/405 files and the
  443 / 430→443 Drive links — file IDs only in sources; not checkable, not
  guessed. Whether the 474 QPST Tool package is still served on the Lenovo
  CDN — no direct URL in sources.
