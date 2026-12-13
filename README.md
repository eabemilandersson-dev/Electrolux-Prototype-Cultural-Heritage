# Electrolux product page prototype

Internal mockup for a report on Electrolux. Not for public deployment.

## Baseline: EW51U1DB (500 Wet Golvtvätt)

`baseline/ew51u1db/` is an unmodified static copy of
https://www.electrolux.se/homecare/vacuum-cleaners/wet--dry-cordless-cleaner/wet--dry-cordless-cleaner/ew51u1db/
captured on 2026-12-13.

- `index.html` – desktop snapshot (captured at 1440 px wide)
- `mobile.html` – mobile snapshot (captured as iPhone 13, 390 px wide)
- `assets/` – all CSS, fonts and images, downloaded from electrolux.se, with every link rewritten to these local files
- `_reference/` – screenshots of the live page at capture time

Open `index.html` directly in a browser, or serve the folder (`python3 -m http.server`).
The page loads nothing from the internet. Links in the page still point to the live electrolux.se.

### How it was made

The live page was rendered in Chromium (Playwright), scrolled to load lazy content,
and the finished DOM was saved. All `<script>` tags were removed, so the page is a
frozen picture of what the site shows: menus, the image carousel, tabs and accordions
do not respond to clicks. Third-party widgets that were not reachable (cookie banner,
analytics, Klarna, reCAPTCHA) are absent. Everything else, including the 4.5 / 22
reviews, price 2 316 SEK and the bundle offer, is as it was on the live page that day.

Desktop screenshot of the copy vs. the live page: 0 differing pixels.

To recapture: `node tools/capture/capture.js <url> <outdir> index.html` and
`node tools/capture/capture.js <url> <outdir> mobile.html mobile` (needs Playwright).

## Proposed changes

Put each proposal in its own folder (e.g. `proposals/01-.../`) as a copy of the baseline,
so the baseline stays unmodified for side-by-side comparison.
