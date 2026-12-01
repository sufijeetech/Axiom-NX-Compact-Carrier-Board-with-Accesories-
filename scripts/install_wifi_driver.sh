#!/usr/bin/env bash
# Only needed for the Intel 8265NGW WiFi module.
set -euo pipefail
sudo apt-get install -y backport-iwlwifi-dkms
echo "Reboot, then run network_check.sh"
