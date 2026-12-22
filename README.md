# Keymeleon - site

Static site for Keymeleon (https://keymeleon.pages.dev), 16 languages.

- `src/strings.json` - all texts, one block per language
- `src/page.html` - page template; `src/privacy-*.html` - privacy pages
- `python3 build.py` - builds `dist/` (root = English with browser-language redirect, `/<code>/` per language)
- Deploy: `npx wrangler pages deploy dist --project-name keymeleon`

Downloads come from GitHub releases of this repo (`v0.2.1`: `Keymeleon-0.2.1-uk.dmg`, `Keymeleon-0.2.1-en.dmg`).
