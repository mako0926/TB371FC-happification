#!/system/bin/sh
# TB371FC Exact Setup — applies Marko's verified Dec 19 2026 system state.
# Requires: TB371FC, unlocked bootloader, Magisk root, LSPosed (for modules).
# Usage: sh apply.sh <assets_dir>
A="$1"
echo "== TB371FC Exact Setup =="
echo "Model: $(getprop ro.product.model)  Build: $(getprop ro.build.display.id)"
if [ "$(getprop ro.product.model)" != "TB371FC" ]; then
  echo "WARNING: not a TB371FC. Package list is model-specific. Aborting."
  exit 1
fi
if [ "$(id -u)" != "0" ]; then echo "ERROR: root required (Magisk)."; exit 1; fi

BK=/sdcard/TB371FC-setup-backup
mkdir -p "$BK"
pm list packages > "$BK/packages-before.txt"
settings list global > "$BK/settings-global-before.txt"
settings list secure > "$BK/settings-secure-before.txt"
settings list system > "$BK/settings-system-before.txt"
echo "Backup saved to $BK"

echo "-- Removing bloat packages (uninstall --user 0, reversible) --"
n=0
while read -r p; do
  [ -z "$p" ] && continue
  if pm list packages | grep -qx "package:$p"; then
    pm uninstall --user 0 "$p" >/dev/null 2>&1 && n=$((n+1))
  fi
done < "$A/remove_packages.txt"
echo "Removed $n packages"

echo "-- Disabling factory leftovers --"
while read -r p; do
  [ -z "$p" ] && continue
  pm disable-user --user 0 "$p" >/dev/null 2>&1
done < "$A/disable_packages.txt"

echo "-- Settings --"
settings put global window_animation_scale 0.5
settings put global transition_animation_scale 0.5
settings put global animator_duration_scale 0.5
settings put global wifi_scan_always_enabled 0
settings put global ble_scan_always_enabled 0
settings put global mobile_data_always_on 0
settings put secure location_mode 2
settings put system peak_refresh_rate 120.0
ime disable com.android.inputmethod.latin/.LatinIME >/dev/null 2>&1

echo "-- Background restrictions --"
while read -r p; do
  [ -z "$p" ] && continue
  cmd appops set "$p" RUN_ANY_IN_BACKGROUND ignore >/dev/null 2>&1
done < "$A/background_restrict.txt"

echo "-- Hosts blocklist (92,030 hosts) --"
mkdir -p /data/adb/modules/hosts/system/etc
cat > /data/adb/modules/hosts/module.prop <<'EOF'
id=hosts
name=Systemless Hosts
version=1.0
versionCode=1
author=Magisk
description=Systemless hosts file
EOF
cp "$A/hosts" /data/adb/modules/hosts/system/etc/hosts
chmod 644 /data/adb/modules/hosts/system/etc/hosts
cp "$A/hosts" /system/etc/hosts 2>/dev/null

echo "-- Network block for ZUI apps + tools --"
mkdir -p /data/adb/service.d
cp "$A/zui-netblock.sh" /data/adb/service.d/zui-netblock.sh
chmod 755 /data/adb/service.d/zui-netblock.sh
sh /data/adb/service.d/zui-netblock.sh
echo "Netblock rules: $(iptables -S OUTPUT | grep -c REJECT)"

echo "-- LSPosed module APKs --"
for apk in WinKeyAllApps-v1.1.apk TaskbarChromeSearch-v2.2.apk HideLeCloudHeader.apk; do
  pm install -r "$A/$apk" 2>&1 | tail -1
done

echo "-- Magisk debloat module --"
if command -v magisk >/dev/null 2>&1; then
  magisk --install-module "$A/tb371fc_debloat_clean-v1.3.zip" 2>&1 | tail -2
else
  echo "Magisk CLI not found; install tb371fc_debloat_clean-v1.3.zip manually in Magisk app"
fi

echo ""
echo "== DONE (automated part) =="
echo "Packages now: $(pm list packages | wc -l)"
echo ""
echo "MANUAL STEPS REMAINING:"
echo "1. LSPosed -> Modules: enable Win Key All Apps (scope: System Framework),"
echo "   Taskbar Chrome Search (scope: PC launcher only),"
echo "   Hide LeCloud Header (scope: Settings). ZUI Tweaks optional."
echo "2. Install third-party apps from Play Store (list in third_party_apps.txt)."
echo "   Gboard, Firefox, Termux, Tailscale, AdAway, Magisk, LSPosed required"
echo "   for full parity."
echo "3. Reboot. Verify: Win key opens all apps, magnifier toggles Chrome search."
echo "Rollback: pm install-existing <package> restores any removed app;"
echo "backup of prior state in $BK"
