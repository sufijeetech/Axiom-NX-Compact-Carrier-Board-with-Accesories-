#!/usr/bin/env bash
# Post-flash verification for Axiom NX (Jetson Orin NX/Nano).
set -u
ok(){ printf "[ OK ] %s\n" "$1"; }; bad(){ printf "[FAIL] %s\n" "$1"; }
echo "== Axiom NX post-flash verification =="
[ -r /etc/nv_tegra_release ] && ok "L4T: $(head -n1 /etc/nv_tegra_release)" || bad "Not a Jetson (L4T release file missing)"
dpkg -s nvidia-jetpack >/dev/null 2>&1 && ok "nvidia-jetpack installed" || bad "nvidia-jetpack missing (sudo apt install nvidia-jetpack)"
findmnt -n -o SOURCE / | grep -q nvme && ok "Root filesystem on NVMe" || bad "Root not on NVMe (check flash storage choice)"
echo "RAM: $(free -h | awk '/Mem:/{print $2}')"
command -v nvpmodel >/dev/null && echo "Power mode: $(sudo nvpmodel -q 2>/dev/null | tail -n1)"
ip -4 addr show wlan0 2>/dev/null | grep -q inet && ok "WiFi has an IP" || bad "wlan0 has no IPv4 address"
ping -c1 -W2 8.8.8.8 >/dev/null 2>&1 && ok "Internet reachable" || bad "No internet"
