#!/usr/bin/env bash
# Installs jetson-stats (provides the `jtop` monitor).
set -euo pipefail
sudo apt update && sudo apt install -y python3-pip
sudo pip3 install -U jetson-stats
echo "Installed. Reboot, then run: jtop"
