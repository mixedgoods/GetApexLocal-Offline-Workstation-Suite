# -*- coding: utf-8 -*-
"""
Single-command rebuild & pricing sync script.
Usage:
  1. Update BUNDLE_PRICE (or individual product prices) in scripts/site_data.py
     and window.GETAPEXLOCAL_CONFIG in docs/site-config.js to match Gumroad.
  2. Run `python scripts/sync_pricing.py` to rebuild all static HTML, JSON-LD,
     FAQs, sitemap.xml, and llms.txt cleanly in one step.
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for script in ["build_home_and_products.py", "build_tools_and_support.py", "repair_remaining_pages.py"]:
    print(f"Running {script}...")
    r = subprocess.run([sys.executable, str(ROOT / script)], check=True)
print("Full site rebuild & pricing sync complete.")
