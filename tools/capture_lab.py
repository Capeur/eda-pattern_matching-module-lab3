#!/usr/bin/env python3
"""Screenshot of the built lab (the A-B measurement on the canonical chip) for the landing page: site_src/img/lab-<lang>.png.

    python3 /home/capeur/.vibe/skills/lesson-animator/scripts/serve.py docs 8090      # in another shell
    python3 tools/capture_lab.py [--base http://127.0.0.1:8090]                       # then rebuild the site

Shows the chip with its five shapes, the keep-out bands, the gap measurer on A-B and the metrics panel (the whole
chip-and-metrics block), in each language.
"""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parents[1]
TOOL = "single-layer-edge-pair"
ap = argparse.ArgumentParser()
ap.add_argument("--base", default="http://127.0.0.1:8090")
args = ap.parse_args()

with sync_playwright() as p:
    b = p.chromium.launch()
    for lang, prefix in (("en", ""), ("fr", "fr/"), ("zh", "zh/")):
        pg = b.new_page(viewport={"width": 1280, "height": 1100}, device_scale_factor=1)
        pg.goto(f"{args.base.rstrip('/')}/{prefix}tools/{TOOL}/index.html", wait_until="networkidle")
        pg.add_style_tag(content="html{scroll-behavior:auto!important}")
        pg.wait_for_function("() => window.__lab !== undefined", timeout=10000)
        pg.select_option("#lab-chal-sel", "measure-ab")
        pg.click("#lab-chal-start")
        pg.locator('button:text-is("A")').click()
        pg.locator('button:text-is("B")').click()
        pg.wait_for_timeout(500)
        pg.wait_for_timeout(800)   # the shared chrome redraws the workspace when its size settles
        out = HERE / "site_src/img" / f"lab-{lang}.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        pg.locator(".tool-layout").screenshot(path=str(out))
        print("wrote", out)
        pg.close()
    b.close()
