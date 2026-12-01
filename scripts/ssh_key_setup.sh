#!/usr/bin/env bash
# Run on your PC. Usage: ssh_key_setup.sh <user>@<jetson-ip>
set -euo pipefail
[ $# -eq 1 ] || { echo "Usage: $0 <user>@<jetson-ip>"; exit 1; }
[ -f ~/.ssh/id_ed25519 ] || ssh-keygen -t ed25519 -N "" -f ~/.ssh/id_ed25519
ssh-copy-id "$1" && echo "Done. Try: ssh $1"
