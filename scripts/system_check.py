#!/usr/bin/env python3
"""Health report for the Jetson: model, JetPack, disk, temperatures."""
import platform, shutil, subprocess, pathlib
def read(p):
    try: return pathlib.Path(p).read_text().strip("\x00\n ")
    except Exception: return "n/a"
print("Model   :", read("/proc/device-tree/model"))
print("OS      :", platform.platform())
r = subprocess.run("dpkg -s nvidia-jetpack 2>/dev/null | grep Version", shell=True, capture_output=True, text=True).stdout.strip()
print("JetPack :", r or "n/a")
t, u, _ = shutil.disk_usage("/")
print(f"Disk    : {u/1e9:.1f}/{t/1e9:.1f} GB used")
for z in sorted(pathlib.Path("/sys/class/thermal").glob("thermal_zone*")):
    v = read(z / "temp")
    print(f"Temp {read(z/'type'):<16}: {int(v)/1000:.1f} C" if v.isdigit() else f"Temp {z.name}: n/a")
