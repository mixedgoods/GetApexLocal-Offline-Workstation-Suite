# CutFlow Pro — Final Gumroad Replacement Listing

- **Product URL:** `https://apexlocallabs.gumroad.com/l/cutflow-pro`
- **Checkout Product Code:** `txxkel`
- **Existing Title (Preserved):** `CutFlow Pro (Desktop Edition)`
- **Price (Preserved):** `$49` one-time
- **Formatting Note for Gumroad:** Paste using Gumroad's rich-text headings/bullets (avoid raw `###` or `---` markdown characters).

---

## Gumroad Short Summary Field (Ready to Paste)

100% offline Windows 10/11 (64-bit) silence remover and -14 LUFS loudness normalizer using local FFmpeg. Tighten talking-head videos, tutorials, and podcasts locally—pay $49 once with no monthly subscriptions or cloud uploads.

---

## Complete Gumroad Description (Ready to Paste)

Stop losing hours manually trimming dead air—and stop uploading gigabytes of raw footage to subscription-based cloud editors. **CutFlow Pro v1.0** is a focused, **100% offline Windows 10 & Windows 11 (64-bit)** desktop utility that detects silent pauses by decibel threshold, cuts dead air with natural breath padding, normalizes spoken audio to **-14 LUFS**, and renders tightened local video or audio files via FFmpeg for a **one-time $49 payment**.

Who CutFlow Pro Is Built For
- YouTube educators, screen-recording tutorial creators, and talking-head channels cleaning long raw takes.
- Podcasters and course instructors who want tighter pacing without scrubbing waveforms by hand for hours.
- Windows creators who want local desktop processing with zero cloud upload queues, zero per-minute credits, and zero monthly renewals.

The Problem It Solves
Raw talking-head recordings and tutorials routinely contain 15%–30% dead air while you pause to think, breathe, or switch windows. Cutting hundreds of gaps manually inside a full NLE is tedious, while cloud silence-removal services charge recurring monthly fees and require uploading multi-gigabyte raw files.

Verified Key Features
- Configurable Silence Detection: Set your exact decibel noise gate (default -35 dB, adjustable from -55 dB to -15 dB) and minimum silence duration (default 0.40s) so short natural pauses stay intact while dead air is removed.
- Natural Breath Padding: Adjustable pre/post speech padding (default 0.08s) prevents clipped syllables and jarring jump cuts.
- One-Click -14 LUFS Broadcast Loudness Normalization: Toggle FFmpeg loudnorm (I=-14, TP=-1.5, LRA=11) to level spoken audio cleanly for YouTube and podcast platforms.
- Container Metadata Stripping: Optional -map_metadata -1 toggle strips camera EXIF and container metadata from exported renders for creator privacy.
- Single-Track Waveform Preview & Live Terminal Log: Inspect your loaded file's audio amplitude profile and monitor cut counts and seconds removed in real time.
- Pure-Python Offline WAV Fallback: Includes a built-in demo WAV generator and a pure-Python .wav silence slicer so you can test or trim .wav audio even before installing FFmpeg.

How the Workflow Runs
1. Open CutFlow Pro on Windows and select a local video or audio file.
2. Adjust the dB silence threshold, minimum silence length, and breath padding seconds.
3. Toggle -14 LUFS loudness normalization and metadata stripping as needed.
4. Click Process to render a tightened local file (*_CUTFLOW.<ext>) right next to your source file—ready to publish immediately or drop onto your favorite editor timeline.

Supported Inputs & Outputs
- Supported Video Inputs: .mp4, .mov, .mkv, .avi, .webm, .flv
- Supported Audio Inputs: .wav, .mp3, .m4a, .aac, .flac, .ogg
- Outputs: Rendered cut & loudness-leveled .mp4/video (H.264 libx264 + AAC 192k) or cleaned audio file (.wav, .mp3, .flac, .m4a/.aac) saved locally as <filename>_CUTFLOW.<ext>.

Networking & Privacy Disclosure
100% offline during media analysis and rendering. CutFlow Pro makes zero background network calls, collects no telemetry, requires no account login, and never uploads your videos or audio. Internet access is only used if you explicitly click the optional in-app WinGet FFmpeg helper or external documentation links.

System Requirements, Dependencies & Honest Limitations
- OS: 64-bit Windows 10 or Windows 11 only (no macOS or Linux build).
- Hardware: 8 GB+ RAM recommended (16 GB recommended for high-bitrate/4K sources) and SSD storage for source and rendered files.
- FFmpeg Dependency: FFmpeg is NOT bundled inside the lightweight 1.17 MB installer. Video and compressed audio processing requires local FFmpeg on your Windows PATH (install free via Windows PowerShell: winget install Gyan.FFmpeg). Uncompressed .wav files can be sliced in pure-Python fallback mode without FFmpeg.
- Rendered Output Scope (No NLE Timeline Export): CutFlow Pro renders finished cut video/audio files. It does NOT export Adobe Premiere Pro (.xml), DaVinci Resolve (.edl), or Final Cut Pro (.fcpxml) timeline interchange files.
- Encoding & Detection Scope: Uses FFmpeg CPU encoding (libx264); render speed depends on your Windows CPU, source resolution, and video length. Detection is deterministic decibel-level analysis (not AI speech transcription—it does not remove spoken filler words like "um" unless they fall below your dB threshold).

Installation, Integrity & Purchase Delivery
After checkout on Gumroad, download the CutFlow Pro Windows ZIP package immediately from your receipt or Gumroad Library. Extract the ZIP to a local folder, verify the SHA-256 checksum of CutFlow-Pro-Setup-1.0.0-x64.exe against https://getapexlocal.com/support using PowerShell Get-FileHash, and run the installer. Because Apex Local Labs is an independent developer without an EV code-signing certificate, Windows SmartScreen may show an "Unknown Publisher" prompt—never disable Windows Defender or SmartScreen; always verify the SHA-256 hash first.

Commercial Multi-PC License & Updates
- Perpetual Multi-PC Commercial License: Covers the purchasing individual or purchasing business across multiple 64-bit Windows 10/11 PCs owned or controlled by that same licensee. Non-transferable; no redistribution, resale, sublicensing, or sharing with unrelated individuals or third parties.
- Updates: Includes free minor updates and bug fixes for v1.x via your Gumroad Library. Future major versions are separate where applicable.

30-Day Technical Compatibility Refund Policy
Protected by our 30-Day Technical Compatibility Refund Policy. Within 30 calendar days of purchase, if CutFlow Pro fails to install, launch, or run its documented features on a supported 64-bit Windows 10 or Windows 11 PC, email support@getapexlocal.com with your Gumroad receipt and error details so our support team has a reasonable opportunity to resolve the covered issue. If a covered compatibility defect cannot be resolved under the policy, we issue a full 100% refund through Gumroad. Full Terms: https://getapexlocal.com/terms

Support & Bundle Option
- Product Page & Specs: https://getapexlocal.com/cutflow-pro
- Installation Guide & SHA-256 Checksums: https://getapexlocal.com/support
- Release Notes: https://getapexlocal.com/updates
- Support Email: support@getapexlocal.com
- Need all 6 utilities? Save $105 with the Complete 6-Tool Pro Bundle ($179 vs. $284 individually): https://apexlocallabs.gumroad.com/l/apex-pro-bundle (Existing individual buyers can email support@getapexlocal.com with receipts for an individually calculated bundle upgrade credit.)
