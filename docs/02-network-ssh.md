# Network & SSH
```bash
ip addr show                                    # find wlan0 IP
sudo apt-get install -y backport-iwlwifi-dkms   # only if Intel WiFi is missing
ssh <username>@<jetson-ip>
```
Dev dependencies:
```bash
sudo apt update
sudo apt install build-essential cmake git genromfs kconfig-frontends
```
