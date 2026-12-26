# Frosty154 1.5.5 for MSFS 2024

Visual snow, windshield frost, melting and wiper effects for the TCPlanes native Tu-154M. Flight dynamics are unchanged. GSX Pro is optional for de-icing.

## RC-44 compatibility

This update fixes the "Expected four aircraft models" and "Unsupported model references" installation errors on RC-44. Frosty154 adds windshield effects to the detailed x0 cockpit and preserves the original x1 through x6 models and their switching thresholds. Keep the TCPlanes aircraft enabled. The original files are read only. Other add-ons overriding the same models may conflict.

Installation and file checks passed with RC-44 (d21b2db, manifest 0.10.0). Visuals in a running simulator have not been verified for this release. Leave manifest.json unchanged. Close MSFS and allow at least 1 GB free plus space for backups.

## Downloads and upgrades

[Windows MSI](./Frosty154-Setup.msi) · [Setup ZIP and manual ZIP](https://github.com/IKI0207/Frosty154/releases/tag/v1.5.5) · [Manual source](https://github.com/IKI0207/Frosty154-Manual) · [SHA-256](./SHA256SUMS.txt)

Choose one edition. The unsigned MSI includes its own runtime. Keep security protections enabled. Extract the Setup ZIP before running the MSI. The GitHub-generated source archive of this repository includes the installer. Use the separate Manual ZIP for the edition without EXE or MSI.

1. Close MSFS and the old manager. Run the MSI, then open **Frosty154 1.5.5** from Start or the desktop. Running the MSI alone updates only the manager.
2. Select the original tu154m-fs-native folder, its library or Community as **Aircraft source**. Choose Community or a writable physical Addons Linker library as **Destination**. Keep the destination outside the aircraft folder.
3. With Linker, disable old Frosty154 links first. Choose **Install** even if upgrading. Confirm the paths. Recognized pairs from 1.5.1 through 1.5.5 move to a dated recovery folder beside the destination. Keep backups disabled.
4. Enable both generated packages and the original aircraft. Open Frosty154 on the EFB. Rebuild after a compatible aircraft update.
5. To remove, close MSFS and disable Frosty154 links. Choose **Uninstall** in the manager with the same physical destination before removing the manager from Windows Settings.

[Full guide](./Guide.txt) · [Source](./src)

Created by Irakli Bazadze (IKI_SIMOPS) with assistance from ChatGPT.
