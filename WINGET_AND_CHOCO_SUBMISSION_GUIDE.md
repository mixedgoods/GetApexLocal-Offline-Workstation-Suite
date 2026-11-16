# 🚀 Microsoft WinGet & Chocolatey Official Submission Guide (DR 96 Backlinks)

This guide provides the exact single-click workflow to land your packages on **Microsoft WinGet** (`microsoft/winget-pkgs`) and **Chocolatey Community Repository** (`chocolatey.org`).

---

## 🪟 1. Microsoft WinGet Submission (`winget install getapexlocal...`)

Microsoft WinGet is the native package manager built into all Windows 10 & 11 machines worldwide. Having your packages indexed gives you **DR 96 do-follow backlinks on GitHub and Microsoft Learn**, plus instant terminal installation for millions of developers.

### Automated Submission with `wingetcreate`:

Run these commands in PowerShell to submit your manifests directly to `microsoft/winget-pkgs`:

```powershell
# Install winget-create if not already installed:
winget install Microsoft.WingetCreate

# Submit CutFlow Pro to WinGet repository:
wingetcreate submit "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\winget-packages\manifests\g\GetApexLocal\CutFlowPro\1.0.0"

# Submit ClipBounty Studio to WinGet repository:
wingetcreate submit "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\winget-packages\manifests\g\GetApexLocal\ClipBountyStudio\1.0.0"

# Submit AgencyPixel Hunter to WinGet repository:
wingetcreate submit "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\winget-packages\manifests\g\GetApexLocal\AgencyPixelHunter\2.4.0"

# Submit DataScrubber Pro to WinGet repository:
wingetcreate submit "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\winget-packages\manifests\g\GetApexLocal\DataScrubberPro\1.0.0"

# Submit PalletProfit Pro to WinGet repository:
wingetcreate submit "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\winget-packages\manifests\g\GetApexLocal\PalletProfitPro\1.1.1"

# Submit ShowBuilder Pro to WinGet repository:
wingetcreate submit "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\winget-packages\manifests\g\GetApexLocal\ShowBuilderPro\1.0.0"
```

*Note: `wingetcreate` will open your GitHub browser prompt once to create a fork of `microsoft/winget-pkgs` and submit the pull request automatically.*

---

## 🍫 2. Chocolatey Repository Submission (`choco install ...`)

All 6 `.nupkg` packages are already compiled and ready in `choco-packages/`.

### 1-Click Push Command:
```powershell
# Set your Chocolatey API Key (from https://community.chocolatey.org/account):
choco apikey --key "<YOUR-CHOCO-API-KEY>" --source https://push.chocolatey.org/

# Push all 6 compiled packages to Chocolatey:
cd "C:\Users\Shawn\.gemini\antigravity\scratch\GetApexLocal-Syndication-Suite\choco-packages"

choco push cutflow-pro\cutflow-pro.1.0.0.nupkg --source https://push.chocolatey.org/
choco push clipbounty-studio\clipbounty-studio.1.0.0.nupkg --source https://push.chocolatey.org/
choco push agencypixel-hunter\agencypixel-hunter.2.4.0.nupkg --source https://push.chocolatey.org/
choco push datascrubber-pro\datascrubber-pro.1.0.0.nupkg --source https://push.chocolatey.org/
choco push palletprofit-pro\palletprofit-pro.1.1.1.nupkg --source https://push.chocolatey.org/
choco push showbuilder-pro\showbuilder-pro.1.0.0.nupkg --source https://push.chocolatey.org/
```

---

## 📦 Verified Live Download Endpoints
Every binary installer used in these manifests is hosted live with HTTP 200:
- `https://getapexlocal.com/downloads/CutFlow-Pro-Setup-1.0.0-x64.exe`
- `https://getapexlocal.com/downloads/ClipBounty-Pro-Setup-1.0.0-x64.exe`
- `https://getapexlocal.com/downloads/AgencyPixel-Hunter-Pro-Setup-2.4.0.exe`
- `https://getapexlocal.com/downloads/DataScrubber-Pro-Setup-1.0.0-x64.exe`
- `https://getapexlocal.com/downloads/PalletProfit-Pro-Setup-1.1.1-x64.exe`
- `https://getapexlocal.com/downloads/ShowBuilder-Pro-Setup-1.0.0-x64.exe`
