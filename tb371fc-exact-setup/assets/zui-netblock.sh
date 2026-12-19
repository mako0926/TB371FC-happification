#!/system/bin/sh
# Block ZUI apps + tools from network (TB371FC Exact Setup)
# Resolves UIDs by package name at boot; skips packages not installed.
# penservice excluded: uid 1000 shared with system_server.
until [ "$(getprop sys.boot_completed)" = "1" ]; do sleep 2; done
for pkg in com.zui.launcher com.zui.desktoplauncher com.zui.camera \
           bin.mt.plus.canary io.github.muntashirakon.AppManager \
           com.franco.kernel vegabobo.dsusideloader; do
  uid=$(cmd package list packages -U "$pkg" 2>/dev/null | grep -o 'uid:[0-9]*' | head -1 | cut -d: -f2)
  [ -z "$uid" ] && continue
  [ "$uid" = "1000" ] && continue
  iptables -C OUTPUT -m owner --uid-owner "$uid" -j REJECT 2>/dev/null || iptables -I OUTPUT -m owner --uid-owner "$uid" -j REJECT
  ip6tables -C OUTPUT -m owner --uid-owner "$uid" -j REJECT 2>/dev/null || ip6tables -I OUTPUT -m owner --uid-owner "$uid" -j REJECT
done
