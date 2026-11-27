# Installer Integrity & SHA-256 Checksum Verification Report

**Verification Date:** November 27, 2026  
**Verification Method:** Independently computed via Windows PowerShell `Get-FileHash -Algorithm SHA256` directly against all six released `.exe` installer binaries in `docs/downloads/` and cross-checked against `downloads/`, `clean_builds/`, `installers_meta.json`, `docs/support.html`, and `docs/index.html`. Zero binaries were rebuilt or substituted.

---

## 1. Independently Calculated SHA-256 Checksums (6 / 6 Exact Match)

| Utility | Version | Exact Installer Filename | Exact Size (Bytes) | Independently Calculated SHA-256 Hash | `installers_meta.json` | `clean_builds/` | `docs/support.html` & `docs/index.html` | Result |
| :--- | :--- | :--- | ---: | :--- | :---: | :---: | :---: | :---: |
| **CutFlow Pro** | `v1.0` | `CutFlow-Pro-Setup-1.0.0-x64.exe` | `1,222,656` | `057575d4e6033f3e38c2309eb5770ea328b636c4d3f3e88e8d45e80f865a4228` | Exact Match | Exact Match | Exact Match | **VERIFIED** |
| **ClipBounty Studio** | `v1.0` | `ClipBounty-Pro-Setup-1.0.0-x64.exe` | `3,209,728` | `042ea67c050a5b2491e0d5500c00b3131b2a8a856af7ae01f34232852a65ae8c` | Exact Match | Exact Match | Exact Match | **VERIFIED** |
| **PalletProfit Pro** | `v1.1.1` | `PalletProfit-Pro-Setup-1.1.1-x64.exe` | `1,313,280` | `632af8a31461b7d116fb4b6b649bb9ce08badd53f3171bf1d9c3d24efd80e501` | Exact Match | Exact Match | Exact Match | **VERIFIED** |
| **ShowBuilder Pro** | `v1.0` | `ShowBuilder-Pro-Setup-1.0.0-x64.exe` | `1,134,080` | `810e9e63b5de18740989d4e37fac855ec2c211051953e22b10e8abbbb8db458c` | Exact Match | Exact Match | Exact Match | **VERIFIED** |
| **DataScrubber Pro** | `v1.0` | `DataScrubber-Pro-Setup-1.0.0-x64.exe` | `1,311,744` | `458053a109503a5f0ecd148eeaa785c910928967b24023eb7e5fa733fea8328a` | Exact Match | Exact Match | Exact Match | **VERIFIED** |
| **AgencyPixel Hunter Pro** | `v2.4.0` | `AgencyPixel-Hunter-Pro-Setup-2.4.0.exe` | `1,902,592` | `9f461399f52650d24318c06b1a0d1d9e969e0a7308cce1fe65f176fa48111a01` | Exact Match | Exact Match | Exact Match | **VERIFIED** |

---

## 2. Support Hub Customer Verification Instructions Audited (`docs/support.html`)

Verified all required customer security and installation guidance on `/support`:
- **Single-File PowerShell Command Present:**
  ```powershell
  Get-FileHash -Path ".\CutFlow-Pro-Setup-1.0.0-x64.exe" -Algorithm SHA256
  ```
- **Bulk Folder PowerShell Command Present:**
  ```powershell
  Get-FileHash -Path ".\*.exe" -Algorithm SHA256 | Format-Table Path, Hash -AutoSize
  ```
- **Customer Procedure Verified:**
  1. Download the Gumroad ZIP package.
  2. Extract the ZIP to a normal local folder (e.g., `C:\ApexLocal\`) before running.
  3. Open PowerShell in the extracted directory.
  4. Run `Get-FileHash` and compare the complete 64-character SHA-256 string against the published table.
  5. Explicit warning: **Do not run an installer if the hash differs**—contact `support@getapexlocal.com`.
- **SmartScreen & Security Hygiene:** Explains transparently that installers are not EV code-signed (so Windows SmartScreen may show "Unknown Publisher"), and explicitly advises customers **never** to disable Windows Defender or SmartScreen.
- **FFmpeg Dependency Accuracy Updated:** Clarified that CutFlow Pro (`1.17 MB`) and ClipBounty Studio (`3.06 MB`) do **not** bundle FFmpeg inside the lightweight installers; local FFmpeg is installed via `winget install Gyan.FFmpeg` (CutFlow Pro also includes a pure-Python `.wav` fallback).

---

## 3. Gumroad Hosted ZIP Delivery Verification Scope

- Public Gumroad listings confirm active ZIP deliverables are attached to all 7 products:
  - `apex-pro-bundle`: `Includes: 8 files · ZIP · 47.5 MB`
  - `cutflow-pro`: `Includes: 1 file · ZIP · 4.3 MB`
  - `clipbounty-studio`: `Includes: 1 file · ZIP · 10.0 MB`
  - `palletprofit-pro`: `Includes: 1 file · ZIP · 4.7 MB`
  - `showbuilder-pro`: `Includes: 1 file · ZIP · 4.9 MB`
  - `datascrubber-pro`: `Includes: 1 file · ZIP · 5.2 MB`
  - `agencypixel-hunter-pro`: `Includes: 1 file · ZIP · 8.7 MB`
- **Owner Verification Needed (Dashboard Unauthenticated):** Because `https://app.gumroad.com/products` requires owner login, internal Gumroad Product Content tabs (exact filenames inside each hosted Gumroad ZIP) could not be inspected directly. Owner should confirm while logged in that each hosted Gumroad ZIP matches the verified `.exe` installer versions and hashes above (and that no duplicate/obsolete installer files exist inside the Content tab).
