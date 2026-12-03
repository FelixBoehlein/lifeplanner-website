# lifeplanner website

Static public website for the lifeplanner beta: start page, privacy policy
(German and English), support, beta information, account deletion and legal
notice. Served by GitHub Pages from the repository root of `main`.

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

The app links to `datenschutz/`, `en/privacy/`, `support/`, `beta/` and
`konto-loeschen/`. Keep these paths stable.
