# Frosty154 1.5.3

Snow on the wings and fuselage, windshield frost, melting snow and wiper effects for the **TCPlanes native Tu-154M** in Microsoft Flight Simulator 2024. Visual effects only. Flight dynamics are unchanged.

## Download for Windows x64

Choose **one** download from the [1.5.3 release](https://github.com/IKI0207/Frosty154/releases/tag/v1.5.3). GitHub's automatic source archives are for repository browsing.

| Download | Contents |
| --- | --- |
| [Windows installer](https://github.com/IKI0207/Frosty154/releases/download/v1.5.3/Frosty154-Setup-1.5.3.msi) | Frosty154 Manager with its own Python runtime |
| [Setup ZIP](https://github.com/IKI0207/Frosty154/releases/download/v1.5.3/Frosty154-Setup-1.5.3.zip) | The same MSI, English guide and checksum. Choose Extract All before running the MSI. |
| [Manual ZIP](https://github.com/IKI0207/Frosty154/releases/download/v1.5.3/Frosty154-Manual-1.5.3.zip) | Python source, EFB scripts, textures and guide. No bundled EXE or MSI. |

The MSI is unsigned. Keep Windows security protections enabled. Check the SHA-256 hashes in the release notes with PowerShell using `Get-FileHash .\Frosty154-Setup-1.5.3.msi` or substitute the downloaded ZIP name.

## Before installation

Install the original TCPlanes aircraft first. Open its manifest.json and check that `package_version` is `0.10.0`. RC numbers such as RC-43 are release labels. A matching manifest is required but compatibility with RC-43 has not been verified. Leave the manifest unchanged. Close MSFS and allow at least 1 GB of free space plus room for backups.

## Install with the manager

1. Run the MSI for your Windows account. Open **Frosty154** from Start or the desktop. The MSI installs the manager. Complete the following steps to add the effects.
2. In **Aircraft source**, browse to the original `tu154m-fs-native` folder containing manifest.json. You can also select Community or a library containing that aircraft.
3. In **Destination**, select your active Community folder for a direct installation. For Addons Linker, follow the next section. Keep the destination outside the aircraft folder.
4. Choose **Install**, verify the resolved path and confirm. Wait for both packages to finish building. Each package should contain manifest.json and layout.json directly inside it.
5. Start MSFS, load the Tu-154M and open **Frosty154** on the EFB. Try 40% snow and 20% frost to check the effects. Select **Follow weather** to return to automatic mode. GSX Pro is optional for ground de-icing.

## MSFS Addons Linker

- Disable existing Frosty154 links before installing or removing packages. Keep the original aircraft available. If the aircraft link uses a different folder name, select that link in Community as the source.
- Choose the physical library folder as **Destination**, for example `D:\MSFS Addons\Winter`. It may be empty, on another drive and have any name. Create the folder first. Both it and its parent must be writable.
- After installation, enable **iki-frosty154-efb**, **zz-iki-frosty154** and the original aircraft in Linker. Check that all three appear in Community. Avoid duplicate direct copies and keep recovery folders disabled.
- If you still see the old folder warning, check you opened version 1.5.3. Use the physical destination and check for leftover linked Frosty154 entries. An empty folder can be a destination only.

## Manual installation

Extract the Manual ZIP outside Community and the library. Review the scripts and install 64-bit Python 3.12 or newer. Open Terminal beside build.py, run `py -3 build.py` and enter the aircraft path. After **Verified**, copy only the two folders inside **Ready-to-copy** into Community or your physical library. Enable both in Linker if used. See the [full manual guide and code](https://github.com/IKI0207/Frosty154-Manual).

## Model files, upgrades and removal

Frosty154 reads the aircraft geometry and behavior files and builds modified copies in a separate package. MSFS loads those overrides while the package is active. Original aircraft files stay intact. Other add-ons overriding the same model paths may conflict. Rebuild after a compatible aircraft update.

The manager moves recognized 1.5.1 through 1.5.3 package pairs to a dated recovery folder beside the destination before replacement. Remove a previous pair first if switching destinations or editions. Do not merge folders.

Close MSFS and disable both Frosty154 links. In the manager select the original physical destination and choose **Uninstall**. Then remove the manager in Windows Settings under Apps. Windows alone removes only the manager. Manual users can move the two Frosty154 folders out of Community or the library. Keep the TCPlanes aircraft installed.

Installation and removal were tested in an isolated library. Live MSFS, Addons Linker and Windows Installer upgrades still need verification.

Created by Irakli Bazadze (IKI_SIMOPS) with assistance from ChatGPT (OpenAI).
