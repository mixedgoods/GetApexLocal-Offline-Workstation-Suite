# Gumroad Hosted Download Integrity Final Report

**Verification Date:** November 27, 2026 (12:12 CST)  
**Dashboard Authentication Status:** **`NOT_AUTHENTICATED`** (`https://app.gumroad.com/products` redirected to `https://gumroad.com/login?next=%2Fproducts`).

> **Strict Honesty Notice:** Inspecting public Gumroad attachment badges (`Includes: 8 files · ZIP · 47.5 MB`, etc.) does **not** prove the contents or SHA-256 hashes of the files hosted inside Gumroad. Because authenticated dashboard access was not available in this session, downloading, extracting, and hashing the Gumroad-hosted ZIP packages could **not** be executed and is explicitly reported as **`UNVERIFIED (BLOCKED BY AUTHENTICATION)`**.

---

## 1. Independently Verified Official Local Installers (`docs/downloads/*.exe` & `docs/support.html`)

Re-computed directly via Windows PowerShell `Get-FileHash -Algorithm SHA256` on November 27, 2026:

| Product | Expected Version | Local Official Installer Filename | Local Size (Bytes) | Independently Calculated Local SHA-256 | Match vs `docs/support.html` |
| :--- | :--- | :--- | ---: | :--- | :---: |
| **CutFlow Pro** | `v1.0` | `CutFlow-Pro-Setup-1.0.0-x64.exe` | `1,222,656` | `057575D4E6033F3E38C2309EB5770EA328B636C4D3F3E88E8D45E80F865A4228` | **EXACT MATCH** |
| **ClipBounty Studio** | `v1.0` | `ClipBounty-Pro-Setup-1.0.0-x64.exe` | `3,209,728` | `042EA67C050A5B2491E0D5500C00B3131B2A8A856AF7AE01F34232852A65AE8C` | **EXACT MATCH** |
| **PalletProfit Pro** | `v1.1.1` | `PalletProfit-Pro-Setup-1.1.1-x64.exe` | `1,313,280` | `632AF8A31461B7D116FB4B6B649BB9CE08BADD53F3171BF1D9C3D24EFD80E501` | **EXACT MATCH** |
| **ShowBuilder Pro** | `v1.0` | `ShowBuilder-Pro-Setup-1.0.0-x64.exe` | `1,134,080` | `810E9E63B5DE18740989D4E37FAC855EC2C211051953E22B10E8ABBBB8DB458C` | **EXACT MATCH** |
| **DataScrubber Pro** | `v1.0` | `DataScrubber-Pro-Setup-1.0.0-x64.exe` | `1,311,744` | `458053A109503A5F0ECD148EEAA785C910928967B24023EB7E5FA733FEA8328A` | **EXACT MATCH** |
| **AgencyPixel Hunter Pro** | `v2.4.0` | `AgencyPixel-Hunter-Pro-Setup-2.4.0.exe` | `1,902,592` | `9F461399F52650D24318C06B1A0D1D9E969E0A7308CCE1FE65F176FA48111A01` | **EXACT MATCH** |

---

## 2. Gumroad Hosted Download Packages Audit Status

| Product | Gumroad Product ID | Public URL | Publicly Observed Attachment Badge | Uploaded Filename | Download Size | Extracted Installer Filename | Installer Version | Extracted Size | Calculated Hosted SHA-256 | Expected SHA-256 | Match Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Complete 6-Tool Bundle** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/apex-pro-bundle` | `Includes: 8 files · ZIP · 47.5 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | All 6 hashes above | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |
| **CutFlow Pro** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/cutflow-pro` | `Includes: 1 file · ZIP · 4.3 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `057575D4...865A4228` | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |
| **ClipBounty Studio** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/clipbounty-studio` | `Includes: 1 file · ZIP · 10.0 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `042EA67C...2A65AE8C` | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |
| **PalletProfit Pro** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/palletprofit-pro` | `Includes: 1 file · ZIP · 4.7 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `632AF8A3...EFD80E501` | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |
| **ShowBuilder Pro** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/showbuilder-pro` | `Includes: 1 file · ZIP · 4.9 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `810E9E63...B8DB458C` | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |
| **DataScrubber Pro** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/datascrubber-pro` | `Includes: 1 file · ZIP · 5.2 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `458053A1...3FEA8328A` | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |
| **AgencyPixel Hunter Pro** | `UNVERIFIED (Auth Required)` | `https://apexlocallabs.gumroad.com/l/agencypixel-hunter-pro` | `Includes: 1 file · ZIP · 8.7 MB` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `UNVERIFIED` | `9F461399...48111A01` | **UNVERIFIED — BLOCKED BY AUTHENTICATION** |

---

## 3. Required Next Step Once Authenticated

1. From the authenticated Gumroad Content tab for each of the 7 products, record uploaded filenames, sizes, and versions, and download the hosted ZIPs without modifying or deleting any attachments.
2. Extract ZIPs safely (rejecting path traversal, running no scripts or installers) into an isolated temporary folder, calculate SHA-256 for every contained `.exe` installer, and verify `6/6` exact matches against the table in Section 1 (and verify the bundle contains all 6 intended current installers with no missing or duplicate current installers).
