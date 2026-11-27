# Complete 6-Tool Bundle (`nvaeer`) — Final Contents & Duplicate Cleanup Verification

**Cleanup Date:** November 27, 2026  
**Product:** The Ultimate Creator, Reseller & Agency 6-Tool Pro Bundle (`nvaeer`)  
**Public URL:** `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`  
**Price:** `$179` (preserved unchanged)  
**Account:** Apex Local Labs (`apexlocallabs`)  
**Result:** **PASS — 2 byte-identical Folder 2 duplicate ZIPs backed up, hash-verified, safely removed, reload-verified, and publicly verified (`6 files · ZIP · 37.8 MB`).**

---

## 1. Before-Removal Attachment Inventory (`8` files across `2` folders)

| Folder | Filename | Size Badge | Exact Bytes | SHA-256 | Action Taken |
| :--- | :--- | :---: | ---: | :--- | :---: |
| Folder 1 (`Untitled`) | `AgencyPixel-Hunter-Pro-Release-Regenerated.zip` | 8.7 MB | `9,106,448` | `FE94C607107C8567DFE2E52D7B46F751F4D4DB36D12725489D765EE6A4CF263F` | **PRESERVED** |
| Folder 1 (`Untitled`) | `ClipBountyPro.zip` | 10.0 MB | `10,440,220` | `19AE93DCA655880560EAE27FB18C0F50A83213B623D6395FC639E69791533EE3` | **PRESERVED** |
| Folder 1 (`Untitled`) | `CutFlow-Pro-Windows-Desktop-Upgrade-REGENERATED.zip` | 4.3 MB | `4,555,300` | `3D2CDAFD7D6C329FD690C912AE49DB3A9D977FC5DE49DDCE6AE90AB6C9B218C7` | **PRESERVED** |
| Folder 1 (`Untitled`) | `DataScrubberPro_Windows_Desktop_Upgrade.zip` | 5.2 MB | `5,454,961` | `689F84E690770887DDCD523C1E0277E643E7DF25EC18B527BD0C1E32C3B346D5` | **PRESERVED** |
| Folder 1 (`Untitled`) | `PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` | 4.7 MB | `4,950,895` | `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840` | **PRESERVED** |
| Folder 1 (`Untitled`) | `ShowBuilder-Pro-Desktop-Download.zip` | 4.9 MB | `5,179,401` | `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E` | **PRESERVED** |
| Folder 2 (`Untitled` — Duplicate) | `PalletProfit-Pro-Desktop-1.1.1-FIXED.zip` | 4.7 MB | `4,950,895` | `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840` | **BACKED UP & REMOVED** |
| Folder 2 (`Untitled` — Duplicate) | `ShowBuilder-Pro-Desktop-Download.zip` | 4.9 MB | `5,179,401` | `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E` | **BACKED UP & REMOVED** |

---

## 2. Duplicate Backup & SHA-256 Verification

Both Folder 2 duplicates were downloaded fresh from `https://gumroad.com/products/nvaeer/edit/content` prior to removal, preserved locally in `reports/bundle-cleanup/backup/` (excluded from Git via `.gitignore` so binary ZIPs are never committed) and in the execution scratch backup directory, and independently hashed with PowerShell `Get-FileHash -Algorithm SHA256`:

- **`PalletProfit-Pro-Desktop-1.1.1-FIXED.zip`**: `4,950,895` bytes — SHA-256 `D4A0300156C5F1011E1C176FCAB5D54980952212FC7E375A455E42E49D8C8840` (**EXACT MATCH** to Folder 1 and individual `qmmcoba` ZIP)
- **`ShowBuilder-Pro-Desktop-Download.zip`**: `5,179,401` bytes — SHA-256 `981C66EB218DC65DE8DCCA6234E276DAEB0FDF9CD9F7861595C0D0C33CA9535E` (**EXACT MATCH** to Folder 1 and individual `qlony` ZIP)

---

## 3. Deletion Safety Check & After-Cleanup Verification (`6` files in `1` folder)

- **Deletion Procedure:** Removed each Folder 2 duplicate attachment individually via its row `Actions (⋮)` → `Delete` menuitem. No customer-entitlement warning dialog was triggered; Folder 1 was completely untouched; the empty Folder 2 container cleared automatically after its second duplicate was deleted.
- **Save & Reload Verification:** Clicked **Save changes** and reloaded `https://gumroad.com/products/nvaeer/edit/content`. Confirmed **1 folder (`Untitled`)** containing **all 6 unique product ZIPs** (`AgencyPixel`, `ClipBounty`, `CutFlow`, `DataScrubber`, `PalletProfit`, `ShowBuilder`).
- **Public Listing Verification:** Reopened `https://apexlocallabs.gumroad.com/l/apex-pro-bundle`. Confirmed:
  - Public badge updated from `8 files · ZIP · 47.5 MB` → **`Includes: 6 files · ZIP · 37.8 MB`**
  - Price remains **`$179`** (one-time payment)
  - Bundle description, licensing, and 30-day compatibility refund disclosures remain completely intact.
- **Hosted Installer SHA-256 Integrity (6 / 6 Preserved Untouched):**
  - `CutFlow-Pro-Setup-1.0.0-x64.exe` (`1,222,656` B): `057575D4E6033F3E38C2309EB5770EA328B636C4D3F3E88E8D45E80F865A4228`
  - `ClipBounty-Pro-Setup-1.0.0-x64.exe` (`3,209,728` B): `042EA67C050A5B2491E0D5500C00B3131B2A8A856AF7AE01F34232852A65AE8C`
  - `PalletProfit-Pro-Setup-1.1.1-x64.exe` (`1,313,280` B): `632AF8A31461B7D116FB4B6B649BB9CE08BADD53F3171BF1D9C3D24EFD80E501`
  - `ShowBuilder-Pro-Setup-1.0.0-x64.exe` (`1,134,080` B): `810E9E63B5DE18740989D4E37FAC855EC2C211051953E22B10E8ABBBB8DB458C`
  - `DataScrubber-Pro-Setup-1.0.0-x64.exe` (`1,311,744` B): `458053A109503A5F0ECD148EEAA785C910928967B24023EB7E5FA733FEA8328A`
  - `AgencyPixel-Hunter-Pro-Setup-2.4.0.exe` (`1,902,592` B): `9F461399F52650D24318C06B1A0D1D9E969E0A7308CCE1FE65F176FA48111A01`

---

## 4. Evidence Screenshots
- Before cleanup (8 files / 2 folders): `reports/final-commercial-release-screenshots/bundle_content_before_cleanup.png`
- After cleanup (6 files / 1 folder, post-reload): `reports/final-commercial-release-screenshots/bundle_content_after_cleanup.png`
- Public bundle listing (`Includes: 6 files · ZIP · 37.8 MB`): `reports/final-commercial-release-screenshots/gumroad_public_00_bundle_gallery_slide1.png`

---

## 5. Final Closeout Read-Only Re-Verification (Nov 27, 2026 — 15:47 CST)
- Re-inspected `https://gumroad.com/products/nvaeer/edit/content` (read-only): confirmed **1 folder (`Untitled`)** containing **all 6 unique product ZIPs** and **0 duplicates**.
- Re-inspected `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` (read-only): HTTP `200`, `$179`, **`Includes: 6 files · ZIP · 37.8 MB`**, intact description, 0 broken images.
- Both duplicate backups remain preserved in `reports/bundle-cleanup/backup/` (excluded from Git). No files were modified.

---

## 6. Final Last-Mile Read-Only Re-Verification (Nov 27, 2026 — 17:16 CST)
- Re-inspected `https://gumroad.com/products/nvaeer/edit/content` (read-only; `Undo`/`Redo` disabled; zero edits): confirmed **1 folder (`Untitled`)**, **all 6 unique product ZIPs**, **0 duplicates**.
- Re-inspected `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` (read-only): HTTP `200`, `$179`, **`Includes: 6 files · ZIP · 37.8 MB`**, `0` broken images.
- **Fresh Screenshots:** `reports/final-commercial-release-screenshots/gumroad_bundle_6_files_reverified_2026-11-27.png`, `reports/final-commercial-release-screenshots/gumroad_public_00_bundle_reverified_2026-11-27.png`.
