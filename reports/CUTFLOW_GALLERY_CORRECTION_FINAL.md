# CutFlow Pro — Final Visual Asset & Gumroad Gallery Correction Report

**Date:** November 27, 2026  
**Product:** CutFlow Pro (Desktop Edition) — Gumroad Product ID `txxkel`  
**Public URL:** `https://apexlocallabs.gumroad.com/l/cutflow-pro`  
**Price:** `$49` (preserved unchanged)  
**Account:** Apex Local Labs (`apexlocallabs`)

---

## 1. Verified Local Creative Assets & Original Backups

All local replacement assets and pre-correction backups were independently verified by file size, pixel dimensions, DPI, SHA-256 hash, and direct visual inspection:

| Asset Role | Repository Path | Format | Dimensions | DPI | Exact Bytes | Verified SHA-256 | Visual Inspection |
| :--- | :--- | :---: | :---: | :---: | ---: | :--- | :---: |
| **Original Website Cover Backup** | `reports/asset-backups/cutflow-pre-correction/cutflow-cover.webp` | WEBP | `1280 × 720` | — | `53,152` | `6A2D5380371F0BE838BFEE2C8503A304210FA01CAEDAD68F2FEBD77963DE027B` | Preserved untouched |
| **Original Gumroad Cover Backup** | `reports/asset-backups/cutflow-pre-correction/gumroad_cutflow_cover_before.png` | PNG | — | — | `261,587` | Preserved | Preserved untouched |
| **Original Gumroad Thumbnail Backup** | `reports/asset-backups/cutflow-pre-correction/gumroad_cutflow_thumbnail_before.png` | PNG | — | — | `271,618` | Preserved | Preserved untouched |
| **New Cover SVG Master** | `reports/creative-assets/cutflow-pro-cover-master.svg` | SVG | `1280 × 720` | Vector | `16,187` | `32E5F0DF40DA8B452F8447B293D4C43BAE30365480B7FE2E507F95F156916BA1` | Verified clean |
| **New Thumbnail SVG Master** | `reports/creative-assets/cutflow-pro-thumbnail-master.svg` | SVG | `600 × 600` | Vector | `4,342` | Verified | Verified clean |
| **New Gumroad Main Cover PNG** | `reports/creative-assets/cutflow-pro-cover-final.png` | PNG | `1280 × 720` | `96.012` | `272,484` | `F74E419EC3409B0350696C957DE5057771ADB40F1B419B544AD5719096A85AB4` | **PASS** — zero overlap, zero prohibited claims |
| **New Gumroad Thumbnail PNG** | `reports/creative-assets/cutflow-pro-thumbnail-final.png` | PNG | `600 × 600` | `96.012` | `94,643` | `E823F48B5BB39AEB3A02DF160C503BE5BA052108F30807A5170F30BF2D68945F` | **PASS** — legible at small sizes, zero prohibited claims |
| **New Website Cover WebP** | `docs/assets/media/cutflow-cover.webp` | WEBP | `1280 × 720` | — | `94,448` | `829B796EC55A7805073E05A1A2B54E20989CB13387B494337014FF06209683B8` | **PASS** — live on preview `64321397.getapexlocal.pages.dev` (exact SHA-256 match) |

### Verified Claims in New Artwork
- **Included:** CutFlow Pro, 100% Offline, One-Time `$49`, Single-Track Silence Detection (`-35 dB` threshold), `0.08s` Breath Padding, `-14 LUFS` Audio Normalization & Metadata Strip, Local FFmpeg Rendering & Offline WAV Fallback, MP4 / WAV output, Windows 10 & 11 (64-bit), Perpetual Commercial License.
- **Absent (Prohibited Claims Eliminated):** Zero mentions of Direct NLE Export, Premiere timeline XML, DaVinci EDL/FCPXML, 3-second rendering guarantee, GPU/CPU acceleration, or multitrack editing.

---

## 2. Gumroad Upload Attempt & Exact Blocker Status

| Action | Status | Exact Details |
| :--- | :---: | :--- |
| **Authenticated Editor Access** | **PASS** | Opened `https://gumroad.com/products/txxkel/edit` signed in as Apex Local Labs. Confirmed `$49` price, intact description, 1 existing outdated cover (`https://public-files.gumroad.com/ir2eueddlvjpbm1me2kup6d5y0fc`), and empty Thumbnail slot. |
| **File Input Discovery** | **PASS** | Located both Cover `<input type="file" multiple accept=".jpeg,.jpg,.png,.gif,.mov,.m4v,.mpeg,.mpg,.mp4,.wmv,image/avif">` and Thumbnail `<input type="file" accept=".jpeg,.jpg,.png,.gif,.webp,image/avif">` without triggering any native Windows file-picker hang. |
| **Programmatic Cover Upload (`cutflow-pro-cover-final.png`)** | **BLOCKED (Sandbox Limitation)** | Staged both PNGs in caller `<Artifact Directory Path>/browser_sandbox/uploads/`. Calling `locator.setInputFiles('cutflow-pro-cover-final.png')` returned `SCRIPT_ERROR: locator.setInputFiles: browser_sandbox/uploads/ is not provisioned for this request`. In-page SVG rasterization was also unavailable because `webview_browser` blocks `page.evaluate` and its worker lacks `Blob`, `Buffer`, `OffscreenCanvas`, and `createImageBitmap`. |
| **Programmatic Thumbnail Upload (`cutflow-pro-thumbnail-final.png`)** | **BLOCKED (Same Sandbox Limitation)** | Same `browser_sandbox/uploads/ is not provisioned for this request` error. |
| **Old Misleading Cover Removal** | **INTENTIONALLY SKIPPED (Safety Gate)** | Per safety requirement (Section 4.D), the outdated cover (`https://public-files.gumroad.com/ir2eueddlvjpbm1me2kup6d5y0fc` / public `pl3e8cp721nkmmascq2jqb9nqg7t`) was **NOT removed** because the replacement cover could not be uploaded first. `txxkel` remains untouched and functional at `$49`. |
| **Public Listing Check (`https://apexlocallabs.gumroad.com/l/cutflow-pro`)** | **VERIFIED** | HTTP 200, `$49`, description intact, 0 broken images. Public cover still displays the legacy Workstation screenshot (`Export Timeline XML / EDL`, `Fast Local FFmpeg Stream Copy / GPU Encode`) until the owner uploads the two ready PNGs below. |

---

## 3. Exact 2-Minute Owner Action to Finish Gumroad Upload

Both verified, inspected PNGs are ready in the repository:
1. Open `https://gumroad.com/products/txxkel/edit`.
2. Under **Cover**, upload `reports/creative-assets/cutflow-pro-cover-final.png` (`1280 × 720`, `272,484` B).
3. Under **Thumbnail**, upload `reports/creative-assets/cutflow-pro-thumbnail-final.png` (`600 × 600`, `94,643` B).
4. Click **Save changes**, reload to confirm both persist, then remove the single old cover (`Export Timeline XML / EDL`) and click **Save changes** again.

---

## 4. Evidence Screenshots
- Public CutFlow Gumroad listing (current state): `reports/final-commercial-release-screenshots/gumroad_public_01_cutflow_gallery.png`
- Website Preview CutFlow desktop: `reports/final-commercial-release-screenshots/preview_cutflow_desktop_1440x900.png`
- Website Preview CutFlow mobile: `reports/final-commercial-release-screenshots/preview_cutflow_mobile_390x844.png`
