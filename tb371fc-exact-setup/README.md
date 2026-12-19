# TB371FC Exact Setup v1.0

One-button APK reproducing Marko's verified Dec 19, 2026 TB371FC
system state on another Lenovo Xiaoxin Pad Pro 12.7 (TB371FC).

APK: TB371FC-Exact-Setup-v1.0.apk (678 KB)
SHA-256: a662889900f20bcc2912eef25e179271903b3c542b7bfe674e598b48a359a39a
Package: ca.marko.tb371fcsetup

## Prerequisites (cannot be done by the APK)
- Same tablet model TB371FC, ZUI 16.0.474 (package list is model-specific;
  the script aborts on other models)
- Unlocked bootloader + Magisk root
- LSPosed installed (for Win Key / Taskbar Search / Hide LeCloud modules)

## What the button does
1. Backs up current package list + all settings to /sdcard/TB371FC-setup-backup/
2. Removes 102 bloat packages via pm uninstall --user 0 (reversible:
   pm install-existing <package>)
3. Disables 6 factory leftovers
4. Settings: 0.5x animations, WiFi/BT scanning off, mobile-data-always-on
   off, battery-saving location, 120 Hz peak, AOSP keyboard disabled
5. Background restrictions (RUN_ANY_IN_BACKGROUND ignore) for 14 apps
6. Installs 92,030-host blocklist as systemless Magisk hosts module
7. Installs boot-persistent network block (ZUI launchers/camera + tools,
   UID resolved by package name at boot)
8. Installs Win Key All Apps v1.1, Taskbar Chrome Search v2.2,
   Hide LeCloud Header v1.1 APKs
9. Installs tb371fc_debloat_clean v1.3 Magisk enforcement module

## Manual steps after the button
1. LSPosed: enable the three modules with scopes System Framework /
   PC launcher only / Settings respectively. ZUI Tweaks optional
   (third-party, not bundled).
2. Install third-party apps from Play Store (assets/third_party_apps.txt).
   Proprietary apps cannot be bundled in the APK. Gboard, Firefox,
   Termux, Tailscale, AdAway needed for full parity.
3. Reboot; verify Win key + magnifier.

## Not included (by design)
Accounts, personal data, files, wallpaper, app data, Tailscale/SSH
identity, Muse app account. Those are per-person.

## Verified
Built and signed (v2+v3), install/launch/uninstall tested on Marko's
TB371FC 2026-12-19, no crash, package count restored to 223 after test.
The apply script itself was NOT re-run on the already-configured tablet;
its steps are the exact commands used to reach the verified state.

## Getting the APK from this repo
The GitHub connector used for upload accepts text only, so the APK is
stored base64-encoded: TB371FC-Exact-Setup-v1.0.apk.b64
Decode: base64 -d TB371FC-Exact-Setup-v1.0.apk.b64 > TB371FC-Exact-Setup-v1.0.apk
Verify SHA-256 a662889900f20bcc2912eef25e179271903b3c542b7bfe674e598b48a359a39a
Or rebuild from source with build.sh (needs Android build-tools 34 + JDK 17;
module APKs/hosts/debloat zip are generated assets, see apply.sh).
