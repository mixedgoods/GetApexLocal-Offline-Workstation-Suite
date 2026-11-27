# Gumroad Hosted Download Integrity & SHA-256 Final Verification Report

**Verification Date:** November 27, 2026 (authenticated download & local extraction ~13:02–13:04 CST)  
**Account:** Apex Local Labs (`apexlocallabs`, authenticated seller Content tabs)  
**Safety Compliance:** Zero installers or scripts were executed. All 14 downloaded original ZIPs were preserved untouched in the conversation's `browser_sandbox/downloads/` directory. Extraction and hashing were performed strictly read-only in an isolated scratch directory / in-memory ZIP stream. No Gumroad uploads, replacements, deletions, or customer-delivery modifications were made.

---

## 1. Distinction of Verification Stages

| Verification Stage | Status | Details |
| :--- | :---: | :--- |
| **Local installer hash verified (`docs/downloads/`)** | **PASS (6 / 6)** | All 6 local `.exe` installers match `docs/support.html` and known official hashes. |
| **Hosted individual ZIP downloaded from Gumroad** | **PASS (6 / 6)** | Downloaded directly via authenticated seller Content tab (`/edit/content`). |
| **Installer extracted / read from hosted ZIP** | **PASS (6 / 6)** | All 6 official setup `.exe` files located inside their respective hosted ZIPs. |
| **Hosted installer SHA-256 matched official hash** | **PASS (6 / 6)** | **100% bit-for-bit SHA-256 match** across all 6 hosted setup executables. |
| **Complete Bundle (`nvaeer`) hosted ZIPs downloaded & verified** | **PASS (8 / 8)** | All 6 unique product ZIPs in Folder 1 + 2 duplicate ZIPs in Folder 2 downloaded; every Bundle ZIP has an **identical archive SHA-256** to the corresponding individual product ZIP. |
| **Unverified files** | **NONE (0)** | Every hosted product ZIP and bundle ZIP on Gumroad has been downloaded and hash-verified. |

---

## 2. Six Individual Hosted Gumroad Packages — Installer SHA-256 Comparison

*(Note on PE header architecture: All 6 NSIS/Inno-style setup stubs report `PE=x86` 32-bit launcher headers that install/target 64-bit Windows 10/11 environments, matching the local released installers in `docs/downloads/` bit-for-bit.)*

| Product (Gumroad ID) | Hosted ZIP Filename & Exact Size | Hosted ZIP SHA-256 | Extracted Setup Executable & Size | File / Product Version | Hosted Extracted EXE SHA-256 | Official Reference SHA-256 | Result |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- | :---: |
| **CutFlow Pro** (`txxkel`) | `CutFlow-Pro-Windows-Desktop-Upgrade-REGENERATED.zip` (`4,555,300` B) | `3D2CDAFD7D6C329FD690C912AE49DB3A9D977FC5DE49DDCE6AE90AB6C9B218C7` | `CutFlow-Pro-Setup-1.0.0-x64.exe` (`1,222,656` B) | `1.0.0.0` | `057575D4E6033F3E38C2309EB5770EA328B636C4D3F3E88E8D45E80F865A4228` | `057575D4E6033F3E38C2309EB5770EA328B636C4D3F3E88E8D45E80F865A4228` | **MATCH** |
| **ClipBounty Studio** (`mvotk`) | `ClipBountyPro.zip` (`10,440,220` B) | `19AE93DCA655880560EAE27FB18C0F50A83213B623D6395FC639E69791533EE3` | `ClipBounty-Pro-Setup-1.0.0-x64.exe` (`3,209,728` B) | `1.0.0.0` | `042EA67C050A5B2491E0D5500C00B3131B2A8A856AF7AE01F34232852A65AE8C` | `042EA67C050A5B2491E0D5500C00B3131B2A8A856AF7AE01F34232852A65AE8C` | **MATCH** |
| **PalletProfit Pro** (`qmmcoba`) | `PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` (`4,950,895` B) | `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840` | `PalletProfit-Pro-Setup-1.1.1-x64.exe` (`1,313,280` B) | `1.1.1.0` | `632AF8A31461B7D116FB4B6B649BB9CE08BADD53F3171BF1D9C3D24EFD80E501` | `632AF8A31461B7D116FB4B6B649BB9CE08BADD53F3171BF1D9C3D24EFD80E501` | **MATCH** |
| **ShowBuilder Pro** (`qlony`) | `ShowBuilder-Pro-Desktop-Download.zip` (`5,179,401` B) | `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E` | `ShowBuilder-Pro-Setup-1.0.0-x64.exe` (`1,134,080` B) | `1.0.0.0` | `810E9E63B5DE18740989D4E37FAC855EC2C211051953E22B10E8ABBBB8DB458C` | `810E9E63B5DE18740989D4E37FAC855EC2C211051953E22B10E8ABBBB8DB458C` | **MATCH** |
| **DataScrubber Pro** (`usbok`) | `DataScrubberPro_Windows_Desktop_Upgrade.zip` (`5,454,961` B) | `689F84E690770887DDCD523C1E0277E643E7DF25EC18B527BD0C1E32C3B346D5` | `DataScrubber-Pro-Setup-1.0.0-x64.exe` (`1,311,744` B) | `1.0.0.0` | `458053A109503A5F0ECD148EEAA785C910928967B24023EB7E5FA733FEA8328A` | `458053A109503A5F0ECD148EEAA785C910928967B24023EB7E5FA733FEA8328A` | **MATCH** |
| **AgencyPixel Hunter Pro** (`lukbvy`) | `AgencyPixel-Hunter-Pro-Release-Regenerated.zip` (`9,106,448` B) | `FE94C607107C8567DFE2E52D7B46F751F4D4DB36D12725489D765EE6A4CF263F` | `AgencyPixel-Hunter-Pro-Setup-2.4.0.exe` (`1,902,592` B) | `2.4.0.0` | `9F461399F52650D24318C06B1A0D1D9E969E0A7308CCE1FE65F176FA48111A01` | `9F461399F52650D24318C06B1A0D1D9E969E0A7308CCE1FE65F176FA48111A01` | **MATCH** |

Each hosted ZIP also contains the portable app `.exe`, uninstaller `.exe`, icon/PNG assets, `README_QUICKSTART.txt`, and project files.

---

## 3. Complete 6-Tool Bundle (`nvaeer`) — Hosted Contents & Duplicate-Folder Observation

The Complete Bundle (`https://apexlocallabs.gumroad.com/l/apex-pro-bundle`) delivers **all 6 products** as individual ZIP files inside Folder 1 (`Untitled`), plus **2 byte-identical duplicate ZIPs** inside a second folder (`Untitled`):

| Folder | Bundle Attachment Filename | Exact Bytes | Bundle ZIP SHA-256 | Matches Individual Product ZIP? |
| :--- | :--- | ---: | :--- | :---: |
| Folder 1 (`Untitled`) | `AgencyPixel-Hunter-Pro-Release-Regenerated.zip` | `9,106,448` | `FE94C607107C8567DFE2E52D7B46F751F4D4DB36D12725489D765EE6A4CF263F` | **IDENTICAL (MATCH)** |
| Folder 1 (`Untitled`) | `ClipBountyPro.zip` | `10,440,220` | `19AE93DCA655880560EAE27FB18C0F50A83213B623D6395FC639E69791533EE3` | **IDENTICAL (MATCH)** |
| Folder 1 (`Untitled`) | `CutFlow-Pro-Windows-Desktop-Upgrade-REGENERATED.zip` | `4,555,300` | `3D2CDAFD7D6C329FD690C912AE49DB3A9D977FC5DE49DDCE6AE90AB6C9B218C7` | **IDENTICAL (MATCH)** |
| Folder 1 (`Untitled`) | `DataScrubberPro_Windows_Desktop_Upgrade.zip` | `5,454,961` | `689F84E690770887DDCD523C1E0277E643E7DF25EC18B527BD0C1E32C3B346D5` | **IDENTICAL (MATCH)** |
| Folder 1 (`Untitled`) | `PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` | `4,950,895` | `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840` | **IDENTICAL (MATCH)** |
| Folder 1 (`Untitled`) | `ShowBuilder-Pro-Desktop-Download.zip` | `5,179,401` | `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E` | **IDENTICAL (MATCH)** |
| Folder 2 (`Untitled` — Duplicate) | `PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` | `4,950,895` | `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840` | **IDENTICAL DUPLICATE** |
| Folder 2 (`Untitled` — Duplicate) | `ShowBuilder-Pro-Desktop-Download.zip` | `5,179,401` | `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E` | **IDENTICAL DUPLICATE** |

**Non-Blocking Hygiene Note (Owner-Optional):** Folder 2 on the Bundle product (`nvaeer/edit/content`) contains two byte-identical duplicate uploads (`PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` and `ShowBuilder-Pro-Desktop-Download.zip`). Per strict preservation rules, nothing was deleted or modified; the owner may optionally remove Folder 2 in Gumroad later so Bundle buyers see a clean 6-file list instead of 8 files.
