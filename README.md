# tintonabraham.in

Portfolio of Tinton Abraham, Principal UX Designer. Single-page site built in plain HTML, CSS and JavaScript on Google's Material Design 3 token system, hosted on Vercel.

## What is in this folder

| Path | Purpose |
|---|---|
| `index.html` | The whole site: tokens, styles, markup and the hash router. No build step. |
| `assets/images/` | WebP images with descriptive names, plus favicon and touch icon PNGs. |
| `assets/video/` | TurboTax prototype walkthrough (MP4). |
| `assets/docs/` | CV PDF served by every "Download CV" link. Replace the file to update the CV everywhere. |
| `assets/fonts/` | Self-hosted Roboto Flex (variable) and a Material Symbols Rounded subset containing only the icons the site uses. |
| `og-image.png` | 1200 x 630 social sharing image. |
| `vercel.json` | Clean URLs, long cache for `/assets`, security headers. |
| `robots.txt`, `sitemap.xml` | Search engine hints. |
| `_archive/` | The previous single-file build, kept for reference. Ignored by git and Vercel. Delete it once the new site is live. |

## Design system

Colors follow the MD3 role model (`--md-sys-color-*`) and were generated with `@material/material-color-utilities` from a deep teal seed (`#0F6E66`) with a warm amber tertiary (`#E09A2E`). Light and dark schemes are both defined in `index.html`. The site follows the visitor's system preference and the moon / sun button in the app bar overrides it (remembered in `localStorage`).

Typography is Roboto Flex on the MD3 type scale (`--md-sys-typescale-*`). Shape uses `--md-sys-shape-corner-*`. Motion uses the MD3 easing and duration tokens, the View Transitions API for page changes, and respects `prefers-reduced-motion`.

To change a color, edit the token values at the top of the `<style>` block. Do not add raw hex values in component rules.

To add an icon, use `<span class="msr" aria-hidden="true">icon_name</span>`, then regenerate the subset font so the glyph exists:

```
pip install fonttools brotli
npm install material-symbols
python3 scripts/subset_icons.py   # run from the repo root
```

### Regenerating the icon subset

`assets/fonts/material-symbols-rounded-subset.woff2` only contains the ligatures currently used in `index.html`. If you add a new icon name, rebuild it from the full `material-symbols` npm package with a fontTools subset that keeps the `rlig` feature and sets `layout_closure=False`. Alternatively, swap the `@font-face` for the Google Fonts stylesheet:

```html
<link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,300..700,0..1,-50..200&display=block" rel="stylesheet"/>
```

## Deploying

### First time: GitHub

```
git init
git add .
git commit -m "Material 3 redesign"
git branch -M main
git remote add origin https://github.com/<your-user>/tinton-portfolio.git
git push -u origin main
```

### First time: Vercel

1. In Vercel, click **Add New > Project** and import the GitHub repo.
2. Framework preset: **Other**. Leave build command and output directory empty (static site).
3. Deploy. Vercel gives you a `*.vercel.app` preview URL.
4. Check the preview at 375, 768 and 1280 px wide, in light and dark.
5. Add the custom domain `tintonabraham.in` under **Settings > Domains** (DNS is already configured; do not change it unless Vercel asks).

### Every later change

Work on a branch, push it, review the Vercel preview URL on the pull request, then merge to `main`. Production deploys from `main` automatically.

## Open items

- **Handled automatically by GitHub Actions** (`.github/workflows/localize-images.yml`) on the first push, or run it by hand if you prefer. 88 case study images (Network Rail, MAPFRE, KOKO, Opatter) plus the KOKO app icon still load from `static.wixstatic.com` and Google Play. `scripts/wix-images-manifest.json` maps every URL to a descriptive local path, and this command downloads them, converts to WebP and rewrites `index.html`:

  ```
  pip install pillow requests
  python3 scripts/localize_images.py          # add --dry-run to preview
  ```

  It is safe to re-run; anything already downloaded is skipped. Commit the new `assets/images/<case>/` folders afterwards.
- The contact form posts to `CONTACT_ENDPOINT` in the script block. It is empty, so the form falls back to opening the visitor's email app. Paste a Formspree (or similar) endpoint to enable direct sending.
- `og-image.png` is a generated placeholder in the new palette. Replace it with a designed version when ready.
