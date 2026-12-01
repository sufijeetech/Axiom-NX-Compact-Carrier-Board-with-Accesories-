#!/usr/bin/env bash
# Installs base development dependencies on the Jetson.
set -euo pipefail
sudo apt update
sudo apt install -y build-essential cmake git genromfs kconfig-frontends
echo "Dev environment ready."
