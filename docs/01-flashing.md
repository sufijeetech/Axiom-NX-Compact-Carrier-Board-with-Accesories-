# Flashing JetPack
Tested with JetPack 6.0 (Ubuntu 22.04) and ROS 2 Humble. Host PC: Ubuntu 22.04.

1. Put the board in recovery mode (small sliding switch).
2. Connect host PC to the designated USB-C port (flashing only).
3. Install NVIDIA SDK Manager and sign in.
4. Select only **Jetson Linux** components.
5. OEM config: **Pre-config**; set username/password; storage: **NVMe**.
6. Press **Flash** and keep the fan unblocked.
7. Power off and move the switch back to **EMMC**.

> Confirm switch and port locations for the Axiom NX in the datasheet; they are described for the Holybro baseboard in the PX4 guide.
