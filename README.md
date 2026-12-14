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

## Proposal 01: Archive Skins

`baseline/ew51u1db/archive-skins/` (`index.html`, `mobile.html`) is the first proposed version.
It is generated from the baseline by `python3 tools/proposals/build-archive-skins.py`, so the
baseline itself never changes. Changes:

1. Warmer palette from the 1920s–30s ads (paper tones, Lux red) while Electrolux navy stays,
   applied by remapping the site's colour tokens in copies of the CSS (`archive-skins/css/`).
2. A finish picker under the product name: Archive Skin Luxmetoden 1926 (default),
   Archive Skin Nothing sucks like Electrolux, or the standard design. It swaps image, name and price.
   The skin images are the group's two campaign posters.
3. One Archive Skins section before the bundle offer and specs; the archive ads, timeline
   and skins for existing models (with the group's customised canister photo) open on demand.
4. The top promo banner is hidden; the news is a small "New" label above the product name.
5. The whole visible page is in English (translations in `tools/proposals/archive-skins-en.json`).
6. A note to readers at the bottom listing what changed and linking to the unchanged page.

Assumptions in the prototype, not facts: prices (skin edition at the standard price, 50 SEK per separate skin), which
series the skins fit, the 2027 launch year, the campaign hashtag. Archive images and the two posters were supplied by the project group.
