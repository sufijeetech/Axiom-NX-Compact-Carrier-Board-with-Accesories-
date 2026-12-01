<div align="center">

# Axiom NX Compact Carrier Board
### Installation, Setup & Troubleshooting Guide

![JetPack](https://img.shields.io/badge/JetPack-6.0-76B900) ![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04-E95420) ![ROS 2](https://img.shields.io/badge/ROS_2-Humble-22314E) ![License](https://img.shields.io/badge/license-MIT-blue)

**Official resources by [Sufi Jee Tech](https://sjtech.pk)**

</div>

Carrier board for **NVIDIA Jetson Orin NX & Orin Nano**, shipped with Orin NX 16GB, 256GB industrial SSD, WiFi, M.2 Key-E/Key-M 2230 slots, cable set and fan.

## What's in the box
| Component | Detail |
|---|---|
| SOM | Jetson Orin NX 16GB |
| Storage | 256GB industrial SSD |
| Connectivity | WiFi |
| Expansion | M.2 Key-E 2230, M.2 Key-M 2230 |
| Accessories | Cable set, cooling fan |

Datasheet: see the `datasheet/` folder.

## Quick start
```text
Recovery mode -> USB-C to PC -> SDK Manager (Jetson Linux, Pre-config, NVMe) -> Flash -> Switch to EMMC
```
1. Flash JetPack 6.0: [docs/01-flashing.md](docs/01-flashing.md)
2. Find the IP and SSH in: [docs/02-network-ssh.md](docs/02-network-ssh.md)
3. On the Jetson:
```bash
git clone <your-repo-url>
cd Axiom-NX-Compact-Carrier-Board
bash scripts/setup_dev_env.sh
bash scripts/post_flash_verify.sh
```
Full printable guide: [Axiom_NX_Guide.pdf](Axiom_NX_Guide.pdf)

## Repository layout
```text
.
├── Axiom_NX_Guide.pdf
├── docs/        specification, flashing, network/SSH, troubleshooting
├── scripts/     setup, verification, power mode, jtop, SSH key
├── tools/       build_pdf.py (regenerates the PDF with brand colours/logo)
├── datasheet/   product datasheet
└── assets/      logo and images
```

## Helper scripts
| Script | Purpose |
|---|---|
| `setup_dev_env.sh` | Install build tools |
| `post_flash_verify.sh` | Verify JetPack, NVMe, WiFi, internet |
| `network_check.sh` | Show IPs and SSH command |
| `install_wifi_driver.sh` | Intel WiFi driver |
| `power_mode.sh` | Show/set nvpmodel |
| `install_jtop.sh` | Install jetson-stats |
| `ssh_key_setup.sh` | Passwordless SSH from PC |
| `system_check.py` | Health report |

## Troubleshooting
See [docs/03-troubleshooting.md](docs/03-troubleshooting.md).

## Credits
Flashing and network steps are adapted from the PX4 documentation for the Holybro Pixhawk Jetson Baseboard (CC BY 4.0). NVIDIA, Jetson and Orin are trademarks of NVIDIA Corporation.
