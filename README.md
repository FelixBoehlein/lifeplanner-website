# lifeplanner website

Minimal public website for the privately used lifeplanner app: a short start
page and the privacy policy (German and English) that external TestFlight
testing needs. Served by GitHub Pages from the repository root of `main`.
No postal address and no server details are published.

- No JavaScript, cookies, analytics or external resources.
- Self-hosted fonts (Figtree, Cormorant Garamond, SIL OFL 1.1; see
  `assets/fonts/OFL-*.txt`), subset to Latin as WOFF2.
- Light and dark mode via `prefers-color-scheme`.

## Editing

Edit the fragments in `content/` and rebuild:

```bash
python3 tools/build.py          # render all pages
python3 tools/build.py --check  # verify the committed output
```

`{{todo:…}}` marks missing details. `DRAFT = True` in `tools/build.py` shows a
draft banner and sets `noindex`. Set it to `False` only after every
placeholder is filled in; the build then refuses pages with placeholders.

The app links to `datenschutz/` and `en/privacy/`. Keep these paths stable.
