#!/usr/bin/env bash
# Prints interface IPs and tests internet connectivity.
set -u
ip -brief addr show
WIFI=$(ip -4 addr show wlan0 2>/dev/null | awk '/inet /{print $2}')
echo "WiFi IP: ${WIFI:-not connected}"
ping -c 2 -W 2 8.8.8.8 >/dev/null 2>&1 && echo "Internet: OK" || echo "Internet: FAILED"
[ -n "${WIFI:-}" ] && echo "SSH: ssh $USER@${WIFI%/*}"
