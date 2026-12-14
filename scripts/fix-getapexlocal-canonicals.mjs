import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS = path.join(ROOT, 'docs');
const COMPARE_DIR = path.join(DOCS, 'compare');

// Exact same-competitor duplicate clones -> consolidated canonical winner
const DUPLICATE_TO_PRIMARY = {
  'timebolt-alternative': 'cutflow-pro-vs-timebolt',
  'timebolt-offline-alternative': 'cutflow-pro-vs-timebolt',
  'recut-offline-alternative': 'cutflow-pro-vs-recut',
  'descript-offline-alternative': 'cutflow-pro-vs-descript',
  'capcut-pro-offline-alternative': 'clipbounty-vs-capcut',
  'opus-clip-alternative': 'clipbounty-vs-opus-clip',
  'opus-clip-offline-alternative': 'clipbounty-vs-opus-clip',
  'klap-offline-alternative': 'clipbounty-vs-klap',
  'vidyo-ai-offline-alternative': 'clipbounty-vs-vidyo-ai',
  'builtwith-clay-alternative': 'agencypixel-vs-builtwith',
  'builtwith-offline-alternative': 'agencypixel-vs-builtwith',
  'hunter-io-offline-alternative': 'agencypixel-vs-hunter',
  'similartech-offline-alternative': 'agencypixel-vs-similartech',
  'wappalyzer-offline-alternative': 'agencypixel-vs-wappalyzer',
  'clay-offline-alternative': 'datascrubber-vs-clay',
  'neverbounce-offline-alternative': 'datascrubber-vs-neverbounce',
  'openrefine-offline-alternative': 'datascrubber-vs-openrefine',
  'zerobounce-offline-alternative': 'datascrubber-vs-zerobounce',
  'list-perfectly-offline-alternative': 'showbuilder-pro-vs-list-perfectly',
  'vendoo-offline-alternative': 'showbuilder-pro-vs-vendoo',
  'b-stock-auction-max-bid-modeler': 'palletprofit-vs-bstock-calculator',
  'b-stock-manifest-analyzer': 'palletprofit-vs-bstock-calculator',
};

// Specific differentiation profiles for every surviving compare page
const COMPARE_DETAILS = {
  'agencypixel-vs-builtwith': {
    competitor: 'BuiltWith',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Live client website DOM/header pixel scanning vs historical domain technology index lookups',
    competitorWin: 'Choose BuiltWith when you need historical web technology adoption timelines across millions of domains without providing your own prospect list.',
    apexWin: 'Choose AgencyPixel Hunter Pro when you already scraped or exported local business URLs (from Google Maps, directories, or CRM CSVs) and want live verification of Meta Pixel, TikTok Pixel, GTM, and Shopify tags for a one-time $59 license.',
    diffPoints: [
      'BuiltWith queries historical indexed datasets via monthly API/pro seats; AgencyPixel Hunter Pro fetches live HTML/headers directly from your Windows PC.',
      'AgencyPixel Hunter Pro exposes missing or broken Meta/TikTok/GA4 tags on current landing pages—ideal for cold outreach hooks.',
      'No per-domain credit deductions when re-auditing updated client sites before discovery calls.'
    ]
  },
  'agencypixel-vs-hunter': {
    competitor: 'Hunter.io',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Technical ad-pixel & CMS gap discovery vs domain email pattern finding',
    competitorWin: 'Choose Hunter.io when you primarily need verified corporate email addresses and role-based contact directories for B2B outreach.',
    apexWin: 'Choose AgencyPixel Hunter Pro when you want actionable technical audit angles (missing Meta Pixel, absent Google Tag Manager, or outdated WordPress/Shopify stacks) alongside public site contact metadata.',
    diffPoints: [
      'Hunter.io specializes in email pattern matching and deliverability checks; AgencyPixel Hunter Pro focuses on marketing pixel & stack diagnostics.',
      'Pair exported CSV results with DataScrubber Pro to normalize phone columns and deduplicate agency prospect sheets.',
      'Unlimited URL scans for a single $59 payment with zero monthly credit caps.'
    ]
  },
  'agencypixel-vs-similartech': {
    competitor: 'SimilarTech',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Lean desktop pixel scanner for boutique agencies vs enterprise sales intelligence subscriptions',
    competitorWin: 'Choose SimilarTech when enterprise RevOps teams require market-share analytics, traffic estimates, and CRM-integrated SaaS datasets.',
    apexWin: 'Choose AgencyPixel Hunter Pro when solo media buyers or small SEO/ad agencies need rapid pixel & CMS verification across custom CSV prospect lists without enterprise contracts.',
    diffPoints: [
      'SimilarTech targets enterprise sales intelligence teams; AgencyPixel Hunter Pro is a lightweight Windows utility priced once at $59.',
      'Scans run multi-threaded directly from your desktop network connection against target URLs you supply.',
      'Instant CSV export ready for cold email personalization columns.'
    ]
  },
  'agencypixel-vs-wappalyzer': {
    competitor: 'Wappalyzer',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Batch desktop CSV domain auditing vs browser-extension single-tab lookups and monthly bulk credits',
    competitorWin: 'Choose Wappalyzer if you mainly inspect single websites interactively in Chrome or need broad API-based technographic enrichment.',
    apexWin: 'Choose AgencyPixel Hunter Pro when you run high-volume CSV lists (500–5,000+ local business websites) and want ad-pixel gap flags + contact details in one local Windows export without credit burn.',
    diffPoints: [
      'Wappalyzer charges recurring monthly tiers for bulk list lookups and API credits; AgencyPixel Hunter Pro handles bulk CSVs for one $59 license.',
      'Built specifically around paid-ads prospecting signals: Meta Pixel, TikTok Pixel, LinkedIn Insight, GTM, Shopify, and WordPress.',
      'Zero cloud queue delays: import a URL CSV and export clean audit columns straight to disk.'
    ]
  },
  'b2b-pixel-detector-for-cold-outreach': {
    competitor: 'Manual Browser Extensions',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Automated multi-threaded CSV domain auditing vs clicking Pixel Helper tab-by-tab',
    competitorWin: 'Choose single-tab browser extensions (like Meta Pixel Helper) when inspecting one client checkout flow manually.',
    apexWin: 'Choose AgencyPixel Hunter Pro when qualifying hundreds of local service or e-commerce domains to find prospects running ads without proper conversion tracking.',
    diffPoints: [
      'Replaces opening 200 tabs one by one with multi-threaded CSV domain batch scanning on Windows.',
      'Outputs structured pass/fail pixel columns so outreach sequences reference the exact missing tag.',
      'Requires internet access only to fetch the target prospect URLs you feed it.'
    ]
  },
  'facebook-pixel-scanner-for-lead-gen': {
    competitor: 'Meta Pixel Helper (Manual)',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Bulk Meta Pixel & GTM gap detection across local business directories',
    competitorWin: 'Choose Meta Pixel Helper when debugging individual event fires (Purchase, Lead, AddToCart) inside Chrome DevTools.',
    apexWin: 'Choose AgencyPixel Hunter Pro when building targeted paid-social agency outreach lists filtered by domains missing Meta Pixel or Google Tag Manager.',
    diffPoints: [
      'Identifies Meta Pixel, GTM, TikTok, and analytics footprints across large local-business URL spreadsheets.',
      'Highlights websites losing attribution data so agencies can pitch concrete tracking setup offers.',
      'Exports clean prospect CSVs with zero per-URL fees.'
    ]
  },
  'shopify-store-detector-for-ecom-agencies': {
    competitor: 'Paid E-Commerce Lead Databases',
    apexTool: 'AgencyPixel Hunter Pro ($59)',
    angle: 'Live Shopify & tracking-stack verification on your own brand lists',
    competitorWin: 'Choose curated e-commerce databases (Store Leads, etc.) when searching by estimated monthly revenue or global Shopify catalog filters.',
    apexWin: 'Choose AgencyPixel Hunter Pro when you already have niche DTC domains and want live confirmation of Shopify themes/scripts, Meta/TikTok pixels, and contact pages locally.',
    diffPoints: [
      'Confirms live Shopify footprints and ad-pixel gaps directly against current storefront HTML.',
      'Avoids stale monthly database snapshots and per-export credit limits.',
      'One-time $59 Windows commercial license.'
    ]
  },
  'bulk-email-deduplication-for-instantly': {
    competitor: 'Spreadsheet Formulas & Cloud Cleaners',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Pre-import CSV hygiene tailored for Instantly.ai sequencer campaigns',
    competitorWin: 'Choose Google Sheets/Excel formulas for quick lists under 2,000 rows that already have uniform column names.',
    apexWin: 'Choose DataScrubber Pro when prepping 20,000–50,000+ raw scraped leads for Instantly.ai without Excel freezing or leaking private lead CSVs to third-party servers.',
    diffPoints: [
      'Strips duplicate email addresses, trims broken whitespace, normalizes casing, and cleans first-name merge fields offline.',
      'Prevents bounced-send wasted warmup capacity before uploading CSVs into Instantly.',
      '100% offline Windows execution: raw prospect lists never leave your hard drive.'
    ]
  },
  'bulk-email-deduplication-for-smartlead': {
    competitor: 'Cloud CSV Tools & Excel',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'High-volume CSV deduplication and column standardization for Smartlead',
    competitorWin: 'Choose built-in Smartlead blocklists only for basic cross-campaign suppression after upload.',
    apexWin: 'Choose DataScrubber Pro when merging multiple Apollo/Clay/scraper CSVs locally on Windows to eliminate duplicates and malformed rows before Smartlead import.',
    diffPoints: [
      'Processes 50,000+ rows locally in seconds with deterministic deduplication rules.',
      'Fixes mangled capitalization, trailing spaces, and broken CSV delimiters before sequencer ingestion.',
      'Flat $39 lifetime fee—no per-row or monthly workspace charges.'
    ]
  },
  'bulk-phone-number-e164-normalizer': {
    competitor: 'Regex & Manual Excel Text-to-Columns',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Batch US phone formatting to E.164 (+1XXXXXXXXXX) for CRM and SMS imports',
    competitorWin: 'Choose lightweight Excel formulas for one-off 50-row contact sheets.',
    apexWin: 'Choose DataScrubber Pro when cleaning tens of thousands of scraped local-business phone numbers into strict E.164 or 10-digit US format for GoHighLevel, Twilio, or dialers.',
    diffPoints: [
      'Normalizes parentheses, dashes, extensions, and missing country codes in one pass offline.',
      'Flags malformed or too-short phone strings instead of silently corrupting CRM imports.',
      'Runs 100% offline with zero data sharing.'
    ]
  },
  'csv-lead-cleaning-for-gohighlevel': {
    competitor: 'GoHighLevel Manual CSV Mapping',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Pre-import GoHighLevel sub-account CSV scrubbing (phones, emails, names)',
    competitorWin: 'Choose GHL’s native import mapper for small, already-clean referral sheets.',
    apexWin: 'Choose DataScrubber Pro before bulk-importing agency client lists into GoHighLevel so duplicate phones/emails and broken E.164 numbers don’t pollute sub-account pipelines.',
    diffPoints: [
      'Standardizes E.164 US phone formatting required by GHL SMS/workflow triggers.',
      'Deduplicates messy multi-source spreadsheets offline before CRM import.',
      'Keeps client PII strictly on your local Windows machine.'
    ]
  },
  'datascrubber-vs-clay': {
    competitor: 'Clay',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Local $39 CSV hygiene & deduplication vs credit-metered cloud enrichment tables',
    competitorWin: 'Choose Clay when you need multi-provider waterfall enrichment, AI web research agents, and live API webhooks.',
    apexWin: 'Choose DataScrubber Pro when you need fast, unlimited offline CSV deduplication, phone normalization, and column cleanup without burning expensive Clay credits on hygiene.',
    diffPoints: [
      'Clean and dedupe 50,000+ raw rows offline *before* importing into Clay so you never waste credits enriching duplicates.',
      'Zero cloud table limits, zero monthly seat fees, and full local privacy for client CSVs.',
      'One-time $39 desktop license complements cloud enrichment stacks.'
    ]
  },
  'datascrubber-vs-neverbounce': {
    competitor: 'NeverBounce',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Pre-verification local deduplication & syntax cleanup vs paid SMTP verification API',
    competitorWin: 'Choose NeverBounce for live SMTP/MX mailbox handshake verification right before sending cold email.',
    apexWin: 'Choose DataScrubber Pro as your zero-cost pre-filter to remove duplicates, syntax typos, and role/junk formatting locally *before* paying NeverBounce per-email verification fees.',
    diffPoints: [
      'Removing 15%–30% duplicate and malformed rows offline directly cuts your NeverBounce credit bill.',
      'Also normalizes phone numbers, names, and CSV columns that email verifiers ignore.',
      '100% offline Windows execution.'
    ]
  },
  'datascrubber-vs-openrefine': {
    competitor: 'OpenRefine',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Purpose-built 1-click lead/reseller presets vs Java/GREL technical data wrangling',
    competitorWin: 'Choose OpenRefine (free open-source) when performing complex multi-step GREL clustering or academic/RDF transformations.',
    apexWin: 'Choose DataScrubber Pro when non-technical agency operators or resellers want fast, predictable email deduplication, E.164 phone formatting, and instant CSV export without Java tuning or GREL scripts.',
    diffPoints: [
      'Pre-built presets for lead lists, outreach CSVs, and phone/email normalization require zero formula coding.',
      'Handles 50,000+ rows natively on Windows without browser memory freezes.',
      'Includes commercial support and 30-day compatibility guarantee.'
    ]
  },
  'datascrubber-vs-zerobounce': {
    competitor: 'ZeroBounce',
    apexTool: 'DataScrubber Pro ($39)',
    angle: 'Offline CSV pre-cleaning to cut bounce-checker credit waste vs live SMTP verification',
    competitorWin: 'Choose ZeroBounce for live server-side SMTP mailbox verification and spam-trap scoring.',
    apexWin: 'Choose DataScrubber Pro to strip duplicate addresses, whitespace corruption, and bad columns locally on Windows *before* spending ZeroBounce verification credits.',
    diffPoints: [
      'Pre-deduplication lowers paid verification volume immediately without uploading raw client spreadsheets.',
      'Standardizes E.164 phone fields and contact names in the same local pass.',
      'One-time $39 license vs recurring verification packs.'
    ]
  },
  'cutflow-pro-vs-capcut-pro': {
    competitor: 'CapCut Pro',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Automated batch offline silence chopping + -14 LUFS loudness vs subscription timeline editing',
    competitorWin: 'Choose CapCut Pro if you want cloud templates, keyframe motion graphics, stickers, and mobile-desktop cloud sync.',
    apexWin: 'Choose CutFlow Pro when your #1 bottleneck is stripping dead-air pauses and leveling audio (-14 LUFS) across long talking-head or podcast recordings completely offline for a single $49 payment.',
    diffPoints: [
      'CutFlow Pro runs 100% offline via local FFmpeg—your unreleased footage is never uploaded to cloud servers.',
      'Consistent -14 LUFS broadcast loudness normalization included automatically.',
      'Note: CutFlow Pro exports tightened MP4/audio files directly (no .xml timeline files); drop the tightened file straight into any NLE.'
    ]
  },
  'cutflow-pro-vs-descript': {
    competitor: 'Descript',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Fast local FFmpeg audio-threshold silence cutting vs cloud transcript-based editing',
    competitorWin: 'Choose Descript when you edit primarily by reading/deleting AI transcripts, overdubbing audio, or collaborating via cloud projects.',
    apexWin: 'Choose CutFlow Pro when you want instant local silence removal and -14 LUFS loudness without waiting for multi-GB cloud uploads, transcription minutes, or monthly seat renewals.',
    diffPoints: [
      'Processes long recordings locally on your PC without burning Descript monthly transcription hours.',
      'Zero cloud upload queues for 4K MP4 or long podcast WAV/MP4 files.',
      'One-time $49 license vs ongoing per-editor monthly billing.'
    ]
  },
  'cutflow-pro-vs-recut': {
    competitor: 'Recut',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Native Windows rendered MP4 + -14 LUFS audio leveling vs XML-focused silence cutter',
    competitorWin: 'Choose Recut when you specifically need non-destructive XML/EDL cut-marker timelines exported into Premiere Pro or DaVinci Resolve without re-encoding.',
    apexWin: 'Choose CutFlow Pro when you want an affordable $49 Windows utility that renders tightened, -14 LUFS loudness-normalized MP4 or audio files ready for immediate upload or rough-cut drop-in.',
    diffPoints: [
      'Honest distinction: CutFlow Pro exports rendered tightened H.264 MP4/audio via FFmpeg (not .xml/.edl timelines).',
      'Built-in -14 LUFS loudness leveling saves a separate audio mastering pass for YouTube and podcasts.',
      '100% offline Windows execution at a single $49 price.'
    ]
  },
  'cutflow-pro-vs-timebolt': {
    competitor: 'TimeBolt',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Streamlined $49 Windows silence cutter + -14 LUFS render vs multi-addon XML workflow',
    competitorWin: 'Choose TimeBolt if you depend on Premiere/Resolve XML timeline markers, speed-up-silence plugins, or cross-platform macOS builds.',
    apexWin: 'Choose CutFlow Pro when you run Windows 10/11 and want fast, zero-bloat silence trimming with built-in -14 LUFS loudness normalization for a one-time $49 license.',
    diffPoints: [
      'CutFlow Pro sets custom dB silence threshold + 0.08s breath padding and renders ready-to-publish tightened MP4/audio locally.',
      'Transparent trade-off: CutFlow Pro does not export XML/EDL timelines; use it for ready-to-post MP4s or drop the tightened MP4 straight onto your NLE track.',
      'One-time $49 commercial license with zero telemetry or internet requirement.'
    ]
  },
  'davinci-resolve-silence-cut-xml-generator': {
    competitor: 'DaVinci Resolve Studio / Manual Cutting',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Pre-trimming dead air into a tightened MP4 before dropping onto your Resolve timeline',
    competitorWin: 'Choose DaVinci Resolve Studio’s built-in Cut/Transcript tools if you already own Studio ($295) and prefer editing raw camera cuts natively inside Resolve.',
    apexWin: 'Choose CutFlow Pro (free Resolve users or rapid batch editors) to pre-strip 20%–40% dead air and level audio to -14 LUFS offline *before* importing a clean, tight MP4 into Resolve.',
    diffPoints: [
      'Note accurately: CutFlow Pro renders a tightened H.264 MP4/audio file via FFmpeg (it does not generate .fcpxml/.xml files).',
      'Cuts rough-cut scrubbing time dramatically for Resolve Free users who lack Studio’s AI transcription tools.',
      'Applies -14 LUFS loudness normalization in the same local render pass.'
    ]
  },
  'premiere-pro-jump-cut-xml-export': {
    competitor: 'Premiere Pro Text-Based Editing / Plugins',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Batch offline pre-tightening vs cloud-dependent Premiere transcription or recurring plugins',
    competitorWin: 'Choose Premiere Pro’s native Text-Based Editing when keeping multi-cam raw clips unrendered on an active Premiere sequence.',
    apexWin: 'Choose CutFlow Pro when you want an instant offline Windows pre-processor that strips dead air and normalizes audio to -14 LUFS before you add B-roll and graphics in Premiere.',
    diffPoints: [
      'Important technical note: CutFlow Pro outputs tightened H.264 MP4/audio via FFmpeg rather than Premiere XML marker files.',
      'Eliminates waiting for Premiere’s speech-to-text indexing on 1–2 hour podcasts or screen recordings.',
      '100% offline Windows execution with zero Adobe plugin incompatibilities.'
    ]
  },
  'offline-jump-cut-editor-for-course-creators': {
    competitor: 'Cloud Course Editors (Camtasia/Descript Cloud)',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Trimming 60-minute tutorial pauses & normalizing mic loudness locally for course modules',
    competitorWin: 'Choose full screen-recorders like Camtasia when you need cursor callouts, zoom animations, and slide annotations in one app.',
    apexWin: 'Choose CutFlow Pro to batch-remove coding/typing silences and standardize -14 LUFS mic volume across dozens of recorded course lessons completely offline.',
    diffPoints: [
      'Keeps proprietary training videos and client demos strictly on your local workstation.',
      'Automatic 0.08s breath padding prevents harsh clipped syllables in instructional narration.',
      'Consistent -14 LUFS volume across every lesson module in your course.'
    ]
  },
  'offline-silence-remover-for-podcasters': {
    competitor: 'Cloud Podcast Studios (Riverside/Descript)',
    apexTool: 'CutFlow Pro ($49)',
    angle: 'Private local dead-air trimming & -14 LUFS mastering for video/audio podcasts',
    competitorWin: 'Choose Riverside or Descript when recording remote multi-track guests in the browser or editing via AI text transcripts.',
    apexWin: 'Choose CutFlow Pro to tighten long local podcast recordings and hit -14 LUFS loudness targets in minutes on Windows with zero upload wait or monthly minute caps.',
    diffPoints: [
      'Ideal for 1–3 hour podcast MP4/audio recordings that take forever to upload on standard connections.',
      'Preserves natural cadence with configurable dB threshold and breath-padding milliseconds.',
      'One-time $49 payment covers unlimited episodes.'
    ]
  },
  'clipbounty-vs-capcut': {
    competitor: 'CapCut',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Automated local 9:16 top/bottom split-screen Shorts batching vs manual timeline editing',
    competitorWin: 'Choose CapCut when crafting single high-effort viral edits with custom animations, trending sound libraries, and cloud templates.',
    apexWin: 'Choose ClipBounty Studio when batch-producing 10–50 vertical 9:16 split-screen clips (speaker top + gameplay/B-roll bottom) locally via FFmpeg without CapCut Pro watermarks or paywalls.',
    diffPoints: [
      'Automates 9:16 split-screen framing, retention B-roll stacking, and burned captions in a dedicated Windows pipeline.',
      'Optional BYO AI API key for clip picking, while core splitting/rendering runs offline via FFmpeg.',
      'Flat $49 lifetime license with zero export watermarks.'
    ]
  },
  'clipbounty-vs-klap': {
    competitor: 'Klap',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Local Windows 9:16 split-screen rendering vs monthly cloud clip-generation quotas',
    competitorWin: 'Choose Klap if you prefer pasting YouTube links into a browser web app with fully managed cloud AI reframing.',
    apexWin: 'Choose ClipBounty Studio when you want local Windows FFmpeg rendering, custom split-screen gameplay/B-roll layouts, and zero monthly export-minute quotas.',
    diffPoints: [
      'Klap bills monthly based on cloud processing minutes; ClipBounty Studio renders unlimited local clips via FFmpeg CPU encoding.',
      'Supports direct local MP4/MKV source files without waiting to upload 10GB VODs.',
      'Optional BYO AI key lets you pay raw token pennies only when you want AI highlight scoring.'
    ]
  },
  'clipbounty-vs-opus-clip': {
    competitor: 'Opus Clip',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'One-time $49 local Windows vertical clipper vs recurring Opus Clip credit subscriptions',
    competitorWin: 'Choose Opus Clip when you want hands-free cloud YouTube-URL ingestion, Virality Score rankings, and browser-based team review.',
    apexWin: 'Choose ClipBounty Studio when clipping high-volume podcasts, streams, or gameplay split-screens locally on Windows without burning monthly cloud render credits.',
    diffPoints: [
      'Local FFmpeg rendering means zero cloud queues, zero watermarks, and zero expiring monthly minutes.',
      'Dedicated top-and-bottom 9:16 split-screen workflow ideal for reaction, podcast, and gaming clip channels.',
      'Single $49 lifetime purchase vs \$15–\$29+/month subscriptions.'
    ]
  },
  'clipbounty-vs-vidyo-ai': {
    competitor: 'Vidyo.ai (Quso.ai)',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Deterministic desktop split-screen clipping vs cloud browser SaaS subscriptions',
    competitorWin: 'Choose Vidyo.ai when you need a browser-based social scheduler and cloud AI caption templates across devices.',
    apexWin: 'Choose ClipBounty Studio when you edit on Windows and want faster local FFmpeg 9:16 split-screen rendering with full ownership over files and zero subscription lock-in.',
    diffPoints: [
      'Works on raw local recordings without multi-hour cloud upload bottlenecks.',
      'Clean split-screen templates pair speaker hooks with retention B-roll automatically.',
      'Optional BYO AI key for highlight discovery; offline core rendering for $49 once.'
    ]
  },
  'munch-offline-alternative': {
    competitor: 'GetMunch',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Affordable $49 Windows vertical clipper vs high-tier \$49+/mo cloud AI clipping',
    competitorWin: 'Choose GetMunch if you want managed cloud trend-keyword matching and social publishing workflows in a browser.',
    apexWin: 'Choose ClipBounty Studio to replace recurring \$49/month SaaS bills with a one-time $49 Windows app built for local 9:16 split-screen Shorts and Reels.',
    diffPoints: [
      'One payment equals one month of GetMunch—every month after is pure savings.',
      'Local FFmpeg CPU rendering (libx264) runs offline on Windows 10 & 11.',
      'Supports optional BYO AI key without forcing platform markups.'
    ]
  },
  'vizard-offline-alternative': {
    competitor: 'Vizard.ai',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Local desktop 9:16 Shorts composer vs cloud export limits and watermarks',
    competitorWin: 'Choose Vizard.ai for browser-based collaborative transcript editing and cloud team workspaces.',
    apexWin: 'Choose ClipBounty Studio when you want watermark-free 1080×1920 vertical split-screen exports rendered directly on your Windows PC.',
    diffPoints: [
      'Zero cloud upload caps or 720p watermark traps on local renders.',
      'Built for top/bottom split-screen Shorts workflows popular on TikTok, Reels, and YouTube Shorts.',
      'Pay $49 once; render unlimited clips locally.'
    ]
  },
  'split-screen-shorts-for-streamers': {
    competitor: 'Manual NLE Masking & Cropping',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Automated facecam-over-gameplay 9:16 framing for Twitch & Kick VODs',
    competitorWin: 'Choose Premiere/Resolve manual nested sequences only when creating custom cinematic highlight montages.',
    apexWin: 'Choose ClipBounty Studio to turn 16:9 livestream VODs into vertical facecam + gameplay split-screen Shorts in a fraction of the time locally on Windows.',
    diffPoints: [
      'Eliminates rebuilding nested crop/scale layers for every single livestream clip.',
      'Pairs crisp top facecam framing with centered bottom gameplay action cleanly.',
      'Outputs ready-to-upload 9:16 MP4 files offline via FFmpeg.'
    ]
  },
  'tiktok-reaction-split-screen-generator': {
    competitor: 'CapCut Web / TikTok Duet Limitations',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Producing clean top/bottom reaction + source-hook Shorts for TikTok & Reels without app watermarks',
    competitorWin: 'Choose native TikTok Duet/Stitch when you specifically want the platform’s interactive attribution link.',
    apexWin: 'Choose ClipBounty Studio when repurposing clean, unwatermarked reaction + source-clip split-screens simultaneously across TikTok, YouTube Shorts, and Instagram Reels.',
    diffPoints: [
      'Balance reaction mic audio and source hook clip volume independently before exporting.',
      'No TikTok watermark baked in, so the exact same 9:16 MP4 posts cleanly to Shorts and Reels.',
      'Renders locally on Windows for a one-time $49 license.'
    ]
  },
  'twitch-clip-to-vertical-short-converter': {
    competitor: 'Browser Clip Converters (Crossclip/StreamLadder)',
    apexTool: 'ClipBounty Studio ($49)',
    angle: 'Unlimited local Twitch/Kick VOD-to-9:16 conversion without 1080p subscription paywalls',
    competitorWin: 'Choose browser converters like StreamLadder/Crossclip only for occasional free 720p single clips.',
    apexWin: 'Choose ClipBounty Studio when converting local Twitch/Kick VOD downloads at full quality with zero recurring monthly subscriptions or cloud export queues.',
    diffPoints: [
      'Avoids 720p/watermark limits and recurring \$10–\$20/mo creator SaaS fees.',
      'Handles multi-hour local OBS/Twitch MP4 recordings straight from disk.',
      'Optional BYO AI key for fast clip-moment detection while rendering locally.'
    ]
  },
  'bulq-manifest-salvage-evaluator': {
    competitor: 'Manual BULQ Spreadsheet Checks',
    apexTool: 'PalletProfit Pro ($39)',
    angle: 'Modeling BULQ salvage & customer-return manifests with true net resale recovery math',
    competitorWin: 'Use quick mental math only for tiny 5-item single-SKU lots with fixed wholesale prices.',
    apexWin: 'Choose PalletProfit Pro to parse large BULQ CSV manifests locally, discount salvage/damaged items realistically, and compute your exact Maximum Safe Bid before auction close.',
    diffPoints: [
      'Factors in buyer’s premium, inbound freight, eBay/Whatnot fees, and non-sellable salvage percentages automatically.',
      'Parses 10,000+ manifest rows locally in seconds—never stalls like giant Excel sheets.',
      'One-time $39 commercial license (offline core; optional direct sheet URL fetch).'
    ]
  },
  'liquidation-pallet-bidding-calculator': {
    competitor: 'Static Excel Markup Templates',
    apexTool: 'PalletProfit Pro ($39)',
    angle: 'Calculating true maximum safe auction bid backward from net proceeds and target ROI',
    competitorWin: 'Use simple spreadsheets for fixed-cost retail arbitrage with zero freight or condition variance.',
    apexWin: 'Choose PalletProfit Pro to solve backward for Maximum Safe Bid after accounting for category recovery rate, damage allowance, inbound LTL freight, and marketplace fee tiers.',
    diffPoints: [
      'Uses the unified US liquidation financial model (also available free in our browser calculator and Chrome extension).',
      'Prevents overbidding on high-MSRP manifests packed with low-recovery salvage units.',
      'Runs locally on Windows for $39 once.'
    ]
  },
  'palletprofit-vs-bstock-calculator': {
    competitor: 'B-Stock Manifest Previews & Manual Calculators',
    apexTool: 'PalletProfit Pro ($39)',
    angle: 'Independent offline B-Stock manifest risk modeling vs marketplace MSRP framing',
    competitorWin: 'Rely on B-Stock’s native portal strictly to download raw manifest CSVs and verify auction closing rules.',
    apexWin: 'Choose PalletProfit Pro to scrub downloaded B-Stock CSVs offline, strip inflated MSRP anchor illusions, model condition depreciation, and lock your walk-away max bid.',
    diffPoints: [
      'Marketplace listings highlight total retail MSRP; PalletProfit Pro models realistic resale recovery and landed freight cost.',
      'Processes thousands of B-Stock manifest line items locally in 2 seconds.',
      'Pairs with our free Chrome extension and Whatnot/eBay calculators.'
    ]
  },
  'palletprofit-vs-excel-manifest-calc': {
    competitor: 'Excel & Google Sheets',
    apexTool: 'PalletProfit Pro ($39)',
    angle: '2-second desktop manifest scrubbing vs fragile VLOOKUPs and browser spreadsheet lag',
    competitorWin: 'Choose Excel/Sheets for custom accounting ledgers or multi-month tax bookkeeping.',
    apexWin: 'Choose PalletProfit Pro during fast auction bidding windows when you need instant CSV manifest parsing, condition risk weighting, and landed-cost ROI math without rebuilding formulas.',
    diffPoints: [
      'Zero broken CSV column formulas when B-Stock, DirectLiquidation, or BULQ change column layouts.',
      'Outputs consistent Maximum Safe Bid targets backed by freight and marketplace fee math.',
      'Runs locally on Windows for a single $39 payment.'
    ]
  },
  'salvage-manifest-profit-margin-calculator': {
    competitor: 'Generic Percentage-of-MSRP Rules',
    apexTool: 'PalletProfit Pro ($39)',
    angle: 'Unit-level salvage margin modeling vs risky "10% of MSRP" guesswork',
    competitorWin: 'Use quick 10% MSRP rules only for rough initial lot screening before downloading the CSV.',
    apexWin: 'Choose PalletProfit Pro before bidding real capital on salvage or customer-return loads where dead stock and LTL shipping swing profit by 30%+.',
    diffPoints: [
      'Applies distinct recovery assumptions to functional vs salvage/uninspected manifest rows.',
      'Models true net margin after marketplace commission, 2.9%+$0.30 processing, and shipping.',
      'Helps resellers walk away cleanly from negative-ROI lots.'
    ]
  },
  'crosslist-offline-alternative': {
    competitor: 'Crosslist',
    apexTool: 'ShowBuilder Pro ($49)',
    angle: 'USB barcode-to-bulk-CSV auction catalog building vs monthly browser crossposting',
    competitorWin: 'Choose Crosslist when syncing already-photographed individual items across Poshmark, Mercari, Depop, and eBay via browser extensions.',
    apexWin: 'Choose ShowBuilder Pro when intake-scanning physical pallets with a USB barcode scanner or manifest CSV to generate ready-to-upload Whatnot Live Show and eBay Seller Hub CSVs locally.',
    diffPoints: [
      'Built for rapid physical pallet intake and live-auction show prep rather than single-item wardrobe crossposting.',
      'Applies fee-safe starting bid formulas straight into your bulk CSV catalog.',
      'Offline-core desktop speed for a one-time $49 price.'
    ]
  },
  'ebay-batch-csv-upload-for-liquidators': {
    competitor: 'Manual eBay Seller Hub Drafts',
    apexTool: 'ShowBuilder Pro ($49)',
    angle: 'Converting pallet barcode scans into eBay Seller Hub Reports bulk upload CSVs',
    competitorWin: 'Choose eBay’s single-item web form for one-off high-value collectibles needing extensive custom photos.',
    apexWin: 'Choose ShowBuilder Pro when liquidating 50–500+ boxed retail returns per pallet and generating standardized eBay Seller Hub CSV sheets locally on Windows.',
    diffPoints: [
      'Captures handheld USB UPC/ASIN scans rapidly into structured bulk listing sheets.',
      'Pre-calculates fee-aware reserve/BIN floors so eBay fees don’t erase pallet margin.',
      'Zero monthly listing-software subscriptions.'
    ]
  },
  'showbuilder-pro-vs-list-perfectly': {
    competitor: 'List Perfectly',
    apexTool: 'ShowBuilder Pro ($49)',
    angle: 'Local barcode-to-Whatnot/eBay CSV catalog builder vs \$29–\$69/mo browser crosslister',
    competitorWin: 'Choose List Perfectly if your workflow centers on cross-posting curated boutique/vintage listings across 10+ social marketplaces in Chrome.',
    apexWin: 'Choose ShowBuilder Pro when running Whatnot live shows or high-volume pallet liquidation and needing instant USB barcode intake into clean bulk CSVs for $49 once.',
    diffPoints: [
      'Replaces slow manual tab entry with fast USB scanner intake and local UPC/ASIN catalog mapping.',
      'Generates Whatnot Live Show CSV and eBay Seller Hub bulk CSV formats directly on Windows.',
      'One-time $49 payment instead of ongoing monthly crossposter tiers.'
    ]
  },
  'showbuilder-pro-vs-vendoo': {
    competitor: 'Vendoo',
    apexTool: 'ShowBuilder Pro ($49)',
    angle: 'Bulk pallet intake & CSV show sheets vs tiered monthly item-limit crosslisting',
    competitorWin: 'Choose Vendoo when managing multi-marketplace inventory sync and auto-delisting for 100–500 boutique items in the cloud.',
    apexWin: 'Choose ShowBuilder Pro when prepping 100+ lots for a Whatnot live auction or bulk eBay upload from a pallet without paying per-item monthly tiers.',
    diffPoints: [
      'No monthly item caps—scan as many pallet lots as your show requires.',
      'Built-in fee-adjusted starting bid calculation protects auction profit margins.',
      'Offline-core Windows desktop app for $49 lifetime.'
    ]
  },
  'whatnot-bulk-csv-inventory-builder': {
    competitor: 'Typing Whatnot Live Listings Manually',
    apexTool: 'ShowBuilder Pro ($49)',
    angle: 'USB barcode scanning & manifest conversion straight into Whatnot’s CSV upload format',
    competitorWin: 'Add items manually in the Whatnot app only when running tiny 5–10 item impromptu streams.',
    apexWin: 'Choose ShowBuilder Pro before running 50–300 lot Whatnot shows so titles, categories, quantities, and fee-safe starting bids upload cleanly in one bulk CSV.',
    diffPoints: [
      'Cuts multi-hour show prep down to minutes using any standard USB barcode scanner.',
      'Pairs seamlessly with our free Whatnot US Rolling 4-Week Tiered Fee Calculator.',
      'One-time $49 commercial license.'
    ]
  }
};

function walkHtml(dir, out = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) walkHtml(full, out);
    else if (ent.name.endsWith('.html')) out.push(full);
  }
  return out;
}

function escapeHtml(s) {
  return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

// 1. Update duplicate clone files -> canonical to winner + noindex, follow + banner
let dupUpdated = 0;
for (const [dupSlug, primarySlug] of Object.entries(DUPLICATE_TO_PRIMARY)) {
  const fp = path.join(COMPARE_DIR, `${dupSlug}.html`);
  if (!fs.existsSync(fp)) throw new Error(`Missing duplicate compare file: ${fp}`);
  let html = fs.readFileSync(fp, 'utf8');
  const primaryUrl = `https://getapexlocal.com/compare/${primarySlug}`;
  html = html.replace(/<link\s+rel=["']canonical["'][^>]*>/i, `<link rel="canonical" href="${primaryUrl}">`);
  if (/<meta\s+name=["']robots["'][^>]*>/i.test(html)) {
    html = html.replace(/<meta\s+name=["']robots["'][^>]*>/i, '<meta name="robots" content="noindex, follow">');
  } else {
    html = html.replace(/<\/head>/i, '  <meta name="robots" content="noindex, follow">\n</head>');
  }
  html = html.replace(/<meta\s+property=["']og:url["'][^>]*>/i, `<meta property="og:url" content="${primaryUrl}">`);
  if (!html.includes('data-canonical-notice="1"')) {
    html = html.replace(
      /(<main\b[^>]*>)/i,
      `$1\n  <div data-canonical-notice="1" style="margin:0 0 24px;padding:14px 18px;border-radius:10px;background:#0f172a;border:1px solid #38bdf8;color:#e2e8f0;font-size:0.9rem;">Consolidated guide: <a href="/compare/${primarySlug}" style="color:#38bdf8;font-weight:700;text-decoration:underline;">View our primary comparison at /compare/${primarySlug} &rarr;</a></div>`
    );
  }
  fs.writeFileSync(fp, html, 'utf8');
  dupUpdated++;
}

// 2. Differentiate ALL 42 surviving compare pages + mobile tap target CSS
let diffUpdated = 0;
for (const [slug, info] of Object.entries(COMPARE_DETAILS)) {
  const fp = path.join(COMPARE_DIR, `${slug}.html`);
  if (!fs.existsSync(fp)) throw new Error(`Missing primary compare file: ${fp}`);
  let html = fs.readFileSync(fp, 'utf8');

  // Ensure index, follow & self-canonical
  html = html.replace(/<link\s+rel=["']canonical["'][^>]*>/i, `<link rel="canonical" href="https://getapexlocal.com/compare/${slug}">`);
  html = html.replace(/<meta\s+name=["']robots["'][^>]*>/i, '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">');

  // Replace generic hero subheadline boilerplate with tailored angle
  html = html.replace(
    /<p class="text-lg text-slate-300 leading-relaxed mb-8">[\s\S]*?<\/p>/i,
    `<p class="text-lg text-slate-300 leading-relaxed mb-8">${escapeHtml(info.angle)}. Compare <strong>${escapeHtml(info.apexTool)}</strong> against <strong>${escapeHtml(info.competitor)}</strong> below—including exact scenarios where ${escapeHtml(info.competitor)} still makes sense vs. where a pay-once Windows utility wins.</p>`
  );

  // Replace generic 3 benefit cards ("Blazing Speed & Zero Lag" boilerplate) with tailored comparison cards
  const customCards = `<!-- Deep-Dive Decision & Trade-Off Cards -->
    <section class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-16" data-differentiated="1">
      <div class="bg-slate-900/60 border border-emerald-500/30 rounded-xl p-6">
        <div class="text-xs font-bold uppercase tracking-wider text-emerald-400 mb-2">When ${escapeHtml(info.apexTool)} Wins</div>
        <h3 class="text-base font-bold text-white mb-2">Best Fit for Local Windows Workflows</h3>
        <p class="text-xs text-slate-300 leading-relaxed">${escapeHtml(info.apexWin)}</p>
      </div>
      <div class="bg-slate-900/60 border border-slate-700 rounded-xl p-6">
        <div class="text-xs font-bold uppercase tracking-wider text-sky-400 mb-2">When ${escapeHtml(info.competitor)} Wins</div>
        <h3 class="text-base font-bold text-white mb-2">Honest Competitor Strengths</h3>
        <p class="text-xs text-slate-300 leading-relaxed">${escapeHtml(info.competitorWin)}</p>
      </div>
      <div class="bg-slate-900/60 border border-slate-800 rounded-xl p-6">
        <div class="text-xs font-bold uppercase tracking-wider text-amber-400 mb-2">Key Technical Differences</div>
        <h3 class="text-base font-bold text-white mb-2">${escapeHtml(info.competitor)} vs. ${escapeHtml(info.apexTool)}</h3>
        <ul class="text-xs text-slate-300 leading-relaxed space-y-2 list-disc pl-4">
          ${info.diffPoints.map((pt) => `<li>${escapeHtml(pt)}</li>`).join('\n          ')}
        </ul>
      </div>
    </section>`;

  html = html.replace(
    /<!-- Deep-Dive Benefits Cards -->[\s\S]*?<\/section>/i,
    customCards
  );

  // Replace generic bottom banner copy if present
  html = html.replace(
    /<h2 class="text-2xl sm:text-4xl font-black text-white mb-4">[\s\S]*?<\/h2>\s*<p class="text-slate-300 max-w-xl mx-auto mb-8 text-sm sm:text-base">[\s\S]*?<\/p>/i,
    `<h2 class="text-2xl sm:text-4xl font-black text-white mb-4">Deciding Between ${escapeHtml(info.competitor)} and ${escapeHtml(info.apexTool)}?</h2>\n      <p class="text-slate-300 max-w-xl mx-auto mb-8 text-sm sm:text-base">${escapeHtml(info.apexWin)}</p>`
  );

  // Ensure mobile tap target >= 44px on compare pages
  if (!html.includes('/* mobile-touch-44 */')) {
    html = html.replace(
      /<\/head>/i,
      `  <style>/* mobile-touch-44 */ @media(max-width:760px){header a,nav a,main a.rounded-xl,footer a{min-height:44px;display:inline-flex;align-items:center;}}</style>\n</head>`
    );
  }

  fs.writeFileSync(fp, html, 'utf8');
  diffUpdated++;
}

// 3. Rewrite internal links across docs/ that pointed to duplicate clones -> point to canonical winner
let linksFixed = 0;
const allHtml = walkHtml(DOCS);
for (const fp of allHtml) {
  const rel = path.relative(DOCS, fp).replace(/\\/g, '/');
  if (rel === 'googlec63f7e8032408675.html') continue;
  let html = fs.readFileSync(fp, 'utf8');
  const orig = html;

  // Cache-bust unified.css consistently
  html = html.replace(/assets\/unified\.css(\?v=[0-9a-zA-Z_-]+)?/g, 'assets/unified.css?v=20261214a');

  // Preload hero image on homepage if missing
  if (rel === 'index.html' && !html.includes('cutflow-hero-windows-v2.webp" fetchpriority="high"')) {
    html = html.replace(
      '<link rel="canonical" href="https://getapexlocal.com/">',
      '<link rel="preload" as="image" href="/assets/media/cutflow-hero-windows-v2.webp" fetchpriority="high">\n  <link rel="canonical" href="https://getapexlocal.com/">'
    );
  }

  // Remap duplicate compare links on non-duplicate pages
  const slugNoExt = rel.startsWith('compare/') ? rel.slice('compare/'.length, -5) : '';
  if (!DUPLICATE_TO_PRIMARY[slugNoExt]) {
    for (const [dupSlug, primarySlug] of Object.entries(DUPLICATE_TO_PRIMARY)) {
      const rx = new RegExp(`((?:https://getapexlocal\\.com)?/compare/)${dupSlug}(?=["'#?])`, 'g');
      html = html.replace(rx, `$1${primarySlug}`);
    }
  }

  if (html !== orig) {
    fs.writeFileSync(fp, html, 'utf8');
    linksFixed++;
  }
}

// 4. Clean up docs/compare/index.html: remove duplicate cards pointing to the same primary URL, update "60" -> "42"
{
  const compIdxPath = path.join(COMPARE_DIR, 'index.html');
  let html = fs.readFileSync(compIdxPath, 'utf8');
  const seenCardTargets = new Set();
  html = html.replace(/<article\b[\s\S]*?<\/article>/gi, (block) => {
    const m = block.match(/href="\/compare\/([^"#?]+)"/i);
    if (!m) return block;
    const target = m[1];
    if (seenCardTargets.has(target)) return '';
    seenCardTargets.add(target);
    return block;
  });
  html = html.replace(/\b60 Guides\b/g, '42 Guides');
  html = html.replace(/\b60 in-depth\b/gi, '42 in-depth');
  html = html.replace(/60 IN-DEPTH HEAD-TO-HEAD COMPARISONS & GUIDES/g, '42 HEAD-TO-HEAD COMPARISONS & GUIDES');
  fs.writeFileSync(compIdxPath, html, 'utf8');
}

// 5. Rebuild docs/sitemap.xml (70 clean canonical URLs) & clean docs/rss.xml
{
  const smPath = path.join(DOCS, 'sitemap.xml');
  const sm = fs.readFileSync(smPath, 'utf8');
  const dupSet = new Set(Object.keys(DUPLICATE_TO_PRIMARY).map((s) => `https://getapexlocal.com/compare/${s}`));
  const keptBlocks = [];
  for (const m of sm.matchAll(/<url>[\s\S]*?<\/url>/gi)) {
    const blk = m[0];
    const loc = blk.match(/<loc>([^<]+)<\/loc>/i)?.[1]?.trim() || '';
    if (!loc || dupSet.has(loc) || loc.includes('/embed/')) continue;
    keptBlocks.push(blk);
  }
  const newSm = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  ${keptBlocks.join('\n  ')}\n</urlset>\n`;
  fs.writeFileSync(smPath, newSm, 'utf8');

  const rssPath = path.join(DOCS, 'rss.xml');
  let rss = fs.readFileSync(rssPath, 'utf8');
  rss = rss.replace(/\s*<item>[\s\S]*?<\/item>/gi, (blk) => {
    const link = blk.match(/<link>([^<]+)<\/link>/i)?.[1]?.trim() || '';
    if (dupSet.has(link) || link.includes('/embed/')) return '';
    return blk;
  });
  fs.writeFileSync(rssPath, rss, 'utf8');
}

console.log(`Updated ${dupUpdated} duplicate clones -> primary canonical + noindex, differentiated ${diffUpdated} primary compare guides, refreshed ${linksFixed} HTML files.`);
