# Troubleshooting
| Symptom | Fix |
|---|---|
| Board not seen by SDK Manager | Recovery switch, data USB-C cable, correct port; check `lsusb \| grep -i nvidia` |
| Boots into recovery again | Move switch back to EMMC |
| No WiFi | `sudo apt-get install -y backport-iwlwifi-dkms` and reboot |
| SSH fails | Re-check IP; same network; `sudo systemctl status ssh` |
| Hot / loud fan | Clear airflow; lower `nvpmodel` mode |
