#!/usr/bin/env bash
# Usage: power_mode.sh        -> show current mode
#        power_mode.sh <id>   -> set mode (see /etc/nvpmodel.conf)
set -euo pipefail
if [ $# -eq 0 ]; then sudo nvpmodel -q; else sudo nvpmodel -m "$1"; sudo nvpmodel -q; fi
