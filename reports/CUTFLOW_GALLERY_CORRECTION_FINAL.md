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

## 2. Gumroad Upload Execution & Final Status (Updated Nov 27, 2026 — 16:06 CST)

| Action | Status | Exact Details |
| :--- | :---: | :--- |
| **Gumroad MCP Connector (`gumroad.com/antigravity/v1/mcp`)** | **BLOCKED (Not Connected)** | Endpoint returned HTTP `401 Unauthorized` (requires interactive OAuth setup in Antigravity MCP UI). Global `~/.gemini/config/mcp_config.json` was intentionally NOT modified to protect the two other active Antigravity jobs. |
| **Cloudflare Preview Static PNG Hosting** | **COMPLETE & VERIFIED** | Staged exact verified PNGs to `docs/assets/media/cutflow-cover-final.png` and `docs/assets/media/cutflow-thumbnail-final.png`, deployed to `overhaul-preview` (`36f8e439-29a3-4bfd-93f7-d5abefe17d50`). Verified over HTTP: both return `200 OK`, `image/png`, exact byte sizes, dimensions, and SHA-256 hashes. |
| **Authenticated Editor Access (`txxkel`)** | **VERIFIED** | Opened `https://gumroad.com/products/txxkel/edit` signed in as Apex Local Labs (`apexlocallabs`). Confirmed `$49` price, intact description, 1 legacy cover (`https://public-files.gumroad.com/ir2eueddlvjpbm1me2kup6d5y0fc`), and empty Thumbnail slot. |
| **Main Cover Upload (`cutflow-cover-final.png`)** | **COMPLETE & VERIFIED** | `locator.setInputFiles` returned `browser_sandbox/uploads/ is not provisioned`. Used Gumroad's native Cover dialog → **External link** with `https://36f8e439.getapexlocal.pages.dev/assets/media/cutflow-cover-final.png` (`POST /links/txxkel/asset_previews` → HTTP 200). Gumroad fetched and stored its own copy (`https://public-files.gumroad.com/jjlkb3d55htr28jjt8ouv93wuv58`), dragged to position #1, clicked **Save changes** (HTTP 200), and reload-verified persistence. |
| **Old Misleading Cover Removal** | **COMPLETE & VERIFIED** | Only AFTER verifying the new cover was stored on Gumroad, primary, and publicly visible, removed ONLY the legacy cover (`https://public-files.gumroad.com/ir2eueddlvjpbm1me2kup6d5y0fc` showing `Export Timeline XML / EDL` / `GPU Encode`), clicked **Save changes** (HTTP 200), and reload-verified only the new cover remains. Local backup preserved in `reports/asset-backups/cutflow-pre-correction/`. |
| **Public Listing Verification (`https://apexlocallabs.gumroad.com/l/cutflow-pro`)** | **VERIFIED** | HTTP 200, `$49` one-time, `Includes: 1 file · ZIP · 4.3 MB`, 0 broken images, 0 carousel tabs, new primary cover live (`https://public-files.gumroad.com/wxjmcqxifmmtfylwnhs4i8tbhbj7`), visually inspected clean. |
| **Separate Thumbnail Upload (`cutflow-thumbnail-final.png`)** | **COMPLETE & VERIFIED (Nov 27, 2026 — 16:52 CST)** | Staged verified `600×600` PNG (`94,643` B, SHA-256 `E823F48B5BB39AEB3A02DF160C503BE5BA052108F30807A5170F30BF2D68945F`) into `browser_sandbox/uploads/` and uploaded via `setInputFiles` into Gumroad's Thumbnail `<input type="file">` (`POST /links/txxkel/thumbnails` → HTTP `200`, hosted at `https://public-files.gumroad.com/xofe5ysgsue91me45b9uzasrxim1`). Saved (`PUT /links/txxkel` → HTTP `200`), reload-verified persistence with primary cover untouched, and verified on `https://gumroad.com/products` and `https://apexlocallabs.gumroad.com/l/cutflow-pro`. See `reports/CUTFLOW_THUMBNAIL_FINAL_STATUS.md`. |

---

## 3. Remaining Owner Actions

**NONE.** Both the CutFlow Pro primary Cover (`1280×720`) and separate Thumbnail (`600×600`) are uploaded, saved, reload-verified, and live on Gumroad (`txxkel`), with the old misleading NLE/EDL/GPU cover removed and backed up locally.

---

## 4. Evidence Screenshots
- **NEW — Saved Thumbnail in Editor (post-reload):** `reports/final-commercial-release-screenshots/gumroad_cutflow_thumbnail_editor_saved_2026-11-27.png`
- **NEW — Products List displaying CutFlow Thumbnail:** `reports/final-commercial-release-screenshots/gumroad_products_list_cutflow_thumbnail_2026-11-27.png`
- **NEW — Public CutFlow Listing (post-thumbnail upload):** `reports/final-commercial-release-screenshots/gumroad_public_01_cutflow_after_thumbnail_2026-11-27.png`
- **Public CutFlow Gumroad listing (updated cover live, legacy cover removed):** `reports/final-commercial-release-screenshots/gumroad_public_01_cutflow_gallery_updated_2026-11-27.png`
- Prior baseline (before update, preserved untouched): `reports/final-commercial-release-screenshots/gumroad_public_01_cutflow_gallery.png`
- Website Preview (`36f8e439`) CutFlow desktop: `reports/final-commercial-release-screenshots/preview_36f8e439_cutflow_desktop_1440x900.png`
- Website Preview (`36f8e439`) CutFlow mobile: `reports/final-commercial-release-screenshots/preview_36f8e439_cutflow_mobile_390x844.png`
