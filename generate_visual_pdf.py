#!/usr/bin/env python3
"""Render the built MkDocs site (site/) into a visual PDF using Playwright (headless Chromium).

This script expects that `mkdocs build` has been run and the static site is available under ./site
It will open site/index.html in a headless Chromium and print it to a PDF.
"""
import os
from pathlib import Path

SITE_INDEX = Path('site/index.html')
OUTPUT_PDF = Path('Documentacao-Visual-Site.pdf')

def main():
    if not SITE_INDEX.exists():
        raise SystemExit('site/index.html not found - run `mkdocs build --clean` first')

    # Use playwright to render the local file
    try:
        from playwright.sync_api import sync_playwright
    except Exception as e:
        raise SystemExit('Playwright is not installed. Install with: pip install playwright && playwright install')

    uri = SITE_INDEX.resolve().as_uri()
    print('Rendering', uri, '->', OUTPUT_PDF)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(uri)
        # wait for network and JS to settle
        page.wait_for_load_state('networkidle')
        # optional: set PDF options
        page.pdf(path=str(OUTPUT_PDF), format='A4', print_background=True)
        browser.close()

    print('PDF written to', OUTPUT_PDF)


if __name__ == '__main__':
    main()
