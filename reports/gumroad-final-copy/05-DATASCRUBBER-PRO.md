# DataScrubber Pro — Final Gumroad Replacement Listing

- **Product URL:** `https://apexlocallabs.gumroad.com/l/datascrubber-pro`
- **Checkout Product Code:** `usbok`
- **Existing Title (Preserved):** `DataScrubber Pro (Desktop Edition)`
- **Price (Preserved):** `$39` one-time
- **Formatting Note for Gumroad:** Paste using Gumroad's rich-text headings/bullets (avoid raw `###` or `---` markdown characters).

---

## Gumroad Short Summary Field (Ready to Paste)

100% offline Windows 10/11 (64-bit) CSV/TSV lead cleaner, smart deduplicator, and contact normalizer. Cleans 100,000 synthetic rows in ~6 seconds locally with split CLEAN + REJECTED audit CSV exports—$39 one-time.

---

## Complete Gumroad Description (Ready to Paste)

Clean, deduplicate, and standardize messy contact and lead spreadsheets directly on your Windows PC—with **zero cloud uploads, zero per-row credits, and zero monthly SaaS subscriptions**. **DataScrubber Pro v1.0** runs **100% offline** across six toggleable hygiene modules and outputs both a ready-to-import **CLEAN CSV** and a full **REJECTED audit CSV** so you never lose track of a single removed row, all for a **one-time $39 payment**.

Who DataScrubber Pro Is Built For
- Outbound agencies, rev-ops analysts, and CRM admins prepping CSV lead lists for HubSpot, GoHighLevel, Instantly, Smartlead, or any CRM that accepts standard CSV imports.
- E-commerce and operations teams cleaning large customer, order, or vendor exports that lag or corrupt leading zeros in Excel.
- Teams handling sensitive client spreadsheets under strict internal privacy policies where uploading raw lists to browser tools is not allowed.

The Problem It Solves
Raw scraped lists and CRM exports arrive full of duplicate contacts, broken whitespace and invisible characters, common email domain typos (like gmial.com or hotmial.com), burner/role-based addresses, mixed US phone formatting with embedded extensions, inconsistent casing, and 4-digit East Coast ZIPs stripped of their leading zero. Importing dirty files causes CRM errors and wastes paid third-party verification credits on obvious duplicates and bad syntax.

Six Verified Active Processing Modules
1. Smart Deduplication: Deduplicate by Email OR Phone (Smart), Email Match Only, Phone Match Only, or Exact Duplicate Row.
2. Email Syntax Validation & Typo Repair: Validates RFC-style email syntax, normalizes casing/whitespace, and repairs 50+ common domain typos (such as gmial.com → gmail.com, hotmial.com → hotmail.com, outlok.com → outlook.com).
3. Disposable / Burner & Role-Based Inbox Filtering: Quarantines known disposable/temp-mail domains (e.g., mailinator.com, yopmail.com, guerrillamail.com) and role-based prefixes (e.g., info@, admin@, support@, noreply@).
4. US 10-Digit Phone Standardization & Extension Splitting: Strips junk/dummy numbers (e.g., 000-000-0000, 1234567890), extracts phone extensions into a dedicated Phone_Ext column, and formats valid 10-digit US/North American numbers into your choice of (XXX) XXX-XXXX, XXX-XXX-XXXX, +1XXXXXXXXXX, or 10-digit digits-only format.
5. Smart Name & Company Normalization: Applies proper casing to contact names, job titles, and cities while preserving common acronyms (CEO, VP, B2B, USA) and standardizing company legal suffixes (LLC, Inc., Corp., Ltd.).
6. Domain, US State, ZIP & Junk Cleanup: Strips http://www. and trailing paths from website domains, converts full US state names to 2-letter codes, restores leading zeros on 4-digit US ZIP codes, cleans invisible characters/extra whitespace, and removes empty or placeholder test rows.

Non-Overwriting Split Audit Exports
Every run writes two timestamped UTF-8 CSV files to your chosen export folder without modifying your original input file:
- <filename>_CLEAN_<timestamp>.csv — Ready for CRM or outreach import.
- <filename>_REJECTED_<timestamp>.csv — Every removed row with an explicit Rejection_Audit_Reason column (Duplicate Email, Invalid Email Syntax, Disposable/Burner, Role-Based Inbox, Blank/Test Row, etc.) so your team can audit 100% of row accounting.

Verified Synthetic Windows Benchmarks
Independently benchmarked directly against the DataScrubberPro.pyw engine on 64-bit Windows with all 6 scrubbing modules enabled and both CLEAN + REJECTED CSVs written to disk (zero row-accounting errors: Clean + Rejected = Raw):
- 10,000 rows (1.14 MB): ~0.684 seconds (~12.46 MB peak Python heap)
- 50,000 rows (5.72 MB): ~2.803 seconds (~60.20 MB peak Python heap)
- 100,000 rows (11.45 MB): ~6.030 seconds (~119.01 MB peak Python heap)
Actual speed and memory usage depend on your Windows CPU, available RAM, column count, and enabled modules.

How the Workflow Runs
1. Select any local .csv, .tsv, or delimited .txt file (auto-detects comma, tab, semicolon, or pipe delimiters and UTF-8/CP1252/Latin-1 encodings).
2. Choose your deduplication mode, US phone format, and which of the 6 cleaning modules to enable.
3. Click Run Scrubber to generate your CLEAN and REJECTED CSV files locally and review the on-screen audit breakdown.

Supported Inputs & Outputs
- Inputs: Local .csv, .tsv, and delimited .txt files.
- Outputs: <filename>_CLEAN_<timestamp>.csv and <filename>_REJECTED_<timestamp>.csv saved to DataScrubber_Exports (or your chosen folder).

Networking & Privacy Disclosure
100% offline during file loading, cleaning, and exporting. DataScrubber Pro has zero network imports in its processing engine, collects zero telemetry, and never uploads your lead or customer files. External links in the top header open your browser only if you explicitly click them.

System Requirements & Honest Limitations
- OS: 64-bit Windows 10 or Windows 11 only (no macOS or Linux build).
- Hardware: 4 GB+ RAM minimum (8 GB+ recommended for 100,000+ row files; files are processed in RAM, so practical maximum file size depends on available system memory).
- Offline Syntax Hygiene Only (Not Live SMTP Verification): DataScrubber Pro validates email syntax, repairs common domain typos, and filters static disposable/role lists offline. It does NOT perform live MX/SMTP mailbox pinging, query live spam-trap feeds, or guarantee that syntax-valid addresses are deliverable—use it before paid SMTP verification tools to avoid paying to verify duplicates and malformed rows.
- US / North American Phone Formatting Scope: Phone normalization validates and formats 10-digit US/NANP numbers (with optional leading 1 / +1XXXXXXXXXX output). It does NOT perform universal international E.164 country-code normalization for non-US numbers.
- Standard CSV Output: Exports standard CSV files that you can import into CRMs; does not connect via direct CRM APIs.

Installation, Integrity & Purchase Delivery
Download the DataScrubber Pro Windows ZIP immediately from Gumroad after purchase. Extract the ZIP locally, verify the SHA-256 hash of DataScrubber-Pro-Setup-1.0.0-x64.exe at https://getapexlocal.com/support using PowerShell Get-FileHash, and run the installer. Windows SmartScreen may display an "Unknown Publisher" notice because Apex Local Labs is an independent studio without an EV certificate—never disable Windows Defender or SmartScreen; always confirm the SHA-256 hash first.

Commercial Multi-PC License & Updates
- Perpetual Multi-PC Commercial License: Covers the purchasing individual or purchasing business across multiple 64-bit Windows 10/11 PCs owned or controlled by that same licensee. Non-transferable; no redistribution, resale, sublicensing, or sharing with unrelated individuals or third parties.
- Updates: Includes free minor updates and bug fixes for v1.x via your Gumroad Library. Future major versions are separate where applicable.

30-Day Technical Compatibility Refund Policy
Protected by our 30-Day Technical Compatibility Refund Policy. Within 30 calendar days of purchase, if DataScrubber Pro fails to install, launch, or run its documented features on a supported 64-bit Windows 10 or Windows 11 PC, email support@getapexlocal.com with your Gumroad receipt and error details so our team has a reasonable opportunity to resolve the covered issue. If a covered compatibility defect cannot be resolved under the policy, we issue a full 100% refund through Gumroad. Full Terms: https://getapexlocal.com/terms

Support & Bundle Option
- Product Page & Specs: https://getapexlocal.com/datascrubber-pro
- Large CSV Cleaning Guide: https://getapexlocal.com/clean-large-csv-guide
- Installation Guide & SHA-256 Checksums: https://getapexlocal.com/support
- Support Email: support@getapexlocal.com
- Pair with AgencyPixel Hunter Pro + 4 more tools: Save $105 with the Complete 6-Tool Pro Bundle ($179 vs. $284 individually): https://apexlocallabs.gumroad.com/l/apex-pro-bundle (Email support@getapexlocal.com with existing receipts for an individually calculated bundle upgrade credit.)
