# -*- coding: utf-8 -*-
"""
Single-command rebuild & pricing sync script.
Usage:
  1. Update BUNDLE_PRICE (or individual product prices) in scripts/site_data.py
     and window.GETAPEXLOCAL_CONFIG in docs/site-config.js to match Gumroad.
  2. Run `python scripts/sync_pricing.py` to rebuild all static HTML, JSON-LD,
     FAQs, sitemap.xml, and llms.txt cleanly in one step.

Note: Custom-managed flagship pages listed in PROTECTED_PAGES (such as
docs/palletprofit-pro.html) are skipped and verified byte-for-byte unchanged.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent
PROTECTED_PAGES = [
    "docs/palletprofit-pro.html",
    "docs/showbuilder-pro.html",
]


def _sha256(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None


before_hashes = {}
for rel in PROTECTED_PAGES:
    target = REPO_ROOT / rel
    before_hashes[rel] = _sha256(target)
    print(f"Protected custom-managed page (will skip/preserve): {rel}")

for script in ["build_home_and_products.py", "build_tools_and_support.py", "repair_remaining_pages.py"]:
    print(f"Running {script}...")
    subprocess.run([sys.executable, str(ROOT / script)], check=True)
    for rel, expected_hash in before_hashes.items():
        after_hash = _sha256(REPO_ROOT / rel)
        if after_hash != expected_hash:
            raise RuntimeError(
                f"Protected custom-managed page {rel} was modified by {script}! "
                f"Expected SHA-256 {expected_hash}, got {after_hash}."
            )

print("Full site rebuild & pricing sync complete (protected custom-managed pages unchanged).")
