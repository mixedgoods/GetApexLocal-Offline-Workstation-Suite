# ClipBounty Studio — Final Gumroad Replacement Listing

- **Product URL:** `https://apexlocallabs.gumroad.com/l/clipbounty-studio`
- **Checkout Product Code:** `mvotk`
- **Existing Title (Preserved):** `ClipBounty Studio (Desktop Edition)`
- **Price (Preserved):** `$49` one-time
- **Formatting Note for Gumroad:** Paste using Gumroad's rich-text headings/bullets (avoid raw `###` or `---` markdown characters).

---

## Gumroad Short Summary Field (Ready to Paste)

Local Windows 10/11 (64-bit) 9:16 vertical split-screen video stacker and hook caption renderer powered by FFmpeg. Batch-render watermark-free Shorts, Reels, and TikToks locally—$49 once, offline core with optional BYO AI hook text.

---

## Complete Gumroad Description (Ready to Paste)

Turn long-form recordings, podcasts, and livestreams into clean **1080×1920 (9:16) vertical split-screen clips** directly on your Windows PC—without monthly cloud clipping subscriptions, export watermarks, or per-minute processing credits. **ClipBounty Studio v1.0** runs its core slicing, compositing, hook caption burning, and FFmpeg rendering locally for a **one-time $49 payment**.

Who ClipBounty Studio Is Built For
- Short-form clippers repurposing streams, podcasts, interviews, and commentary into YouTube Shorts, TikToks, and Instagram Reels.
- Creators who publish split-screen (speaker top + gameplay/B-roll bottom) formats daily and want predictable local batch exports without hitting cloud credit walls.
- Windows editors who prefer owning a lightweight desktop renderer over renting $15–$60/month web tools.

The Problem It Solves
Cloud clipping platforms meter your workflow by monthly processing minutes, add watermarks on lower tiers, and require uploading multi-gigabyte VODs before you can render a single clip. Meanwhile, manually slicing and stacking 9:16 split-screen layouts with hook banners in a full NLE slows down daily short-form output.

Verified Key Features
- 9:16 Split-Screen & Full-Frame Vertical Compositing: Stack primary video (top 1080×960 pane) over looping gameplay or B-roll footage (bottom 1080×960 pane) into crisp 1080×1920 (9:16) vertical .mp4 clips—or render full-frame 9:16 crops when no bottom B-roll is selected.
- Batch Sequential Clip Slicing: Configure clip duration and maximum clip count to render numbered non-overwriting .mp4 batches straight to your chosen desktop export folder.
- 6 Burned-In Hook Caption Styles: Overlay top, center, or bottom hook banners using FFmpeg drawtext (with .ass subtitle fallback), configurable for the full clip or first N seconds, plus an optional custom creator handle watermark.
- Broadcast Audio & Privacy Controls: Toggle -14 LUFS loudness normalization (loudnorm) and container metadata stripping (-map_metadata -1) on every clip.
- Offline Hook Presets + Optional BYO AI Hook Helper: Includes 10 built-in offline hook presets that work with zero API keys, plus an optional Bring-Your-Own-Key setting for OpenAI or Groq if you want AI-generated 5-word hook caption suggestions.
- Optional Local URL Fetcher: Paste a direct media link or supported video URL to save source footage locally before rendering.

How the Workflow Runs
1. Select your local primary video (and optional bottom-pane gameplay/B-roll video) and choose an export folder.
2. Set clip length, max clip count, hook text, visual style preset, placement (top/center/bottom), and duration.
3. Toggle -14 LUFS loudness leveling and metadata stripping as desired.
4. Click Render to batch-export 1080×1920 vertical .mp4 clips directly to your Windows SSD—zero Apex Local Labs watermarks and zero per-minute caps.

Supported Inputs & Outputs
- Supported Video Inputs: .mp4, .mov, .mkv, .webm (local files, plus optional user-triggered URL download).
- Outputs: 1080×1920 (9:16, 30 fps) vertical .mp4 clips encoded with H.264 (libx264) and AAC 192k audio, saved locally without overwriting prior renders.

Exact Networking & Privacy Disclosure
- Core Workflow (100% Offline): Video slicing, 9:16 split-screen compositing, burned-in hook captions, -14 LUFS normalization, and FFmpeg MP4 rendering run completely offline on your Windows PC. No account login or API key is required.
- Optional BYO OpenAI / Groq AI Hook Generator (User-Triggered Only): Disabled by default ("Offline — 0 Credits / No Key Needed"). If you explicitly choose OpenAI or Groq, enter your own API key, and click Generate Hook Idea, ClipBounty Studio sends ONLY a single short text prompt ("Write 1 short punchy 5-word viral TikTok top hook caption in ALL CAPS") to api.openai.com or api.groq.com. Your video files, audio tracks, and local file paths are NEVER sent to OpenAI or Groq.
- Optional URL Downloader (User-Triggered Only): Connects over the internet ONLY if you explicitly paste a remote http/https video URL and trigger the URL download button (which fetches the media locally via yt-dlp or direct HTTP and may install/update yt-dlp if not present).

System Requirements, Dependencies & Honest Limitations
- OS: 64-bit Windows 10 or Windows 11 only (no macOS or Linux build).
- Hardware: 8 GB+ RAM recommended, multi-core CPU, and SSD storage for smooth video rendering.
- FFmpeg Dependency: FFmpeg/FFprobe is NOT bundled inside the lightweight 3.06 MB installer. Install free local FFmpeg on PATH via Windows PowerShell: winget install Gyan.FFmpeg.
- Encoding & Feature Scope: Renders on your Windows CPU using FFmpeg libx264 (render speed depends on CPU cores, clip count, and source bitrate; hardware GPU encoding is not guaranteed in the shipped build). Does not include cloud social auto-posting, AI face-tracking auto-reframing, automatic speech-to-word transcription, or proprietary "virality score" rankings. Does not guarantee social media views, reach, or monetization payouts.

Installation, Integrity & Purchase Delivery
Download the ClipBounty Studio Windows ZIP immediately from Gumroad after checkout. Extract the ZIP locally, verify the SHA-256 checksum of ClipBounty-Pro-Setup-1.0.0-x64.exe at https://getapexlocal.com/support using PowerShell Get-FileHash, and run the installer. Windows SmartScreen may show an "Unknown Publisher" notice because Apex Local Labs is an independent studio without an EV signing certificate—never disable Windows Defender or SmartScreen; verify the published SHA-256 hash first.

Commercial Multi-PC License & Updates
- Perpetual Multi-PC Commercial License: Covers the purchasing individual or purchasing business across multiple 64-bit Windows 10/11 PCs owned or controlled by that same licensee. Non-transferable; no redistribution, resale, sublicensing, or sharing with unrelated individuals or third parties.
- Updates: Includes free minor updates and bug fixes for v1.x via your Gumroad Library. Future major versions are separate where applicable.

30-Day Technical Compatibility Refund Policy
Protected by our 30-Day Technical Compatibility Refund Policy. Within 30 calendar days of purchase, if ClipBounty Studio fails to install, launch, or run its documented features on a supported 64-bit Windows 10 or Windows 11 PC, email support@getapexlocal.com with your Gumroad receipt and error details so our team has a reasonable opportunity to resolve the covered issue. If a covered compatibility defect cannot be resolved under the policy, we issue a full 100% refund through Gumroad. Full Terms: https://getapexlocal.com/terms

Support & Bundle Option
- Product Page & Specs: https://getapexlocal.com/clipbounty-studio
- Installation Guide & SHA-256 Checksums: https://getapexlocal.com/support
- Release Notes: https://getapexlocal.com/updates
- Support Email: support@getapexlocal.com
- Need CutFlow Pro and 4 more utilities? Save $105 with the Complete 6-Tool Pro Bundle ($179 vs. $284 individually): https://apexlocallabs.gumroad.com/l/apex-pro-bundle (Email support@getapexlocal.com with existing receipts for an individually calculated bundle upgrade credit.)
