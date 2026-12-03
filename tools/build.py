#!/usr/bin/env python3
"""Render the static lifeplanner website from content/*.html fragments.

Usage: python3 tools/build.py [--check]

Every page gets the same header, navigation and footer with relative links,
so the site works below any GitHub Pages path. No scripts, cookies, external
fonts or third-party requests. `--check` fails when the rendered output
differs from the committed files or when a page still contains placeholders
while DRAFT is False.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'content'
# Keep True until the owner approved the texts and personal details.
DRAFT = True
UPDATED = '3. Dezember 2026'
UPDATED_EN = 'December 3, 2026'

# (output path, content fragment, title, language, navigation key)
PAGES = [
    ('index.html', 'start.de.html', 'lifeplanner', 'de', 'start'),
    ('datenschutz/index.html', 'privacy.de.html', 'Datenschutzerklärung', 'de', 'privacy'),
    ('support/index.html', 'support.de.html', 'Support & Kontakt', 'de', 'support'),
    ('beta/index.html', 'beta.de.html', 'Beta-Teilnahme', 'de', 'beta'),
    ('konto-loeschen/index.html', 'deletion.de.html', 'Kontolöschung', 'de', 'deletion'),
    ('impressum/index.html', 'imprint.de.html', 'Impressum', 'de', 'imprint'),
    ('en/index.html', 'start.en.html', 'lifeplanner', 'en', 'start'),
    ('en/privacy/index.html', 'privacy.en.html', 'Privacy Policy', 'en', 'privacy'),
    ('en/support/index.html', 'support.en.html', 'Support & Contact', 'en', 'support'),
    ('en/beta/index.html', 'beta.en.html', 'Beta Testing', 'en', 'beta'),
    ('en/account-deletion/index.html', 'deletion.en.html', 'Account Deletion', 'en', 'deletion'),
    ('404.html', 'notfound.html', 'Seite nicht gefunden', 'de', None),
]

LINKS = {
    'de': {'start': 'index.html', 'beta': 'beta/', 'support': 'support/',
           'privacy': 'datenschutz/', 'deletion': 'konto-loeschen/', 'imprint': 'impressum/',
           'other': 'en/'},
    'en': {'start': 'en/', 'beta': 'en/beta/', 'support': 'en/support/',
           'privacy': 'en/privacy/', 'deletion': 'en/account-deletion/', 'imprint': 'impressum/',
           'other': 'index.html'},
}
LABELS = {
    'de': {'start': 'Start', 'beta': 'Beta', 'support': 'Support', 'privacy': 'Datenschutz',
           'deletion': 'Kontolöschung', 'imprint': 'Impressum', 'other': 'English',
           'skip': 'Zum Inhalt springen', 'nav': 'Hauptnavigation', 'footer': 'Rechtliches',
           'draft': 'Entwurf – noch nicht veröffentlicht. Markierte Angaben fehlen noch und '
                    'werden vor der Veröffentlichung ergänzt.',
           'note': 'Diese Webseite setzt keine Cookies, lädt keine externen Inhalte und verwendet '
                   'keine Analyse-Werkzeuge. Zum Hosting siehe Datenschutzerklärung.',
           'updated': 'Stand: ' + UPDATED},
    'en': {'start': 'Home', 'beta': 'Beta', 'support': 'Support', 'privacy': 'Privacy',
           'deletion': 'Account deletion', 'imprint': 'Legal notice (German)', 'other': 'Deutsch',
           'skip': 'Skip to content', 'nav': 'Main navigation', 'footer': 'Legal',
           'draft': 'Draft – not yet published. Highlighted details are still missing and '
                    'will be completed before publication.',
           'note': 'This website sets no cookies, loads no external content and uses no '
                   'analytics. See the privacy policy for hosting details.',
           'updated': 'Last updated: ' + UPDATED_EN},
}
TODO = re.compile(r'\{\{todo:([^}]+)\}\}')


def render(out, fragment, title, lang, key):
    depth = out.count('/')
    root = '../' * depth
    body = (CONTENT / fragment).read_text()
    body = TODO.sub(lambda m: '<mark class="todo">[' + html.escape(m.group(1)) + ']</mark>', body)
    body = body.replace('{{root}}', root)
    links, labels = LINKS[lang], LABELS[lang]

    def href(name):
        return root + links[name]

    nav = '\n'.join(
        '        <li><a href="%s"%s>%s</a></li>' % (
            href(name), ' aria-current="page"' if name == key else '', labels[name])
        for name in ('start', 'beta', 'support', 'privacy', 'other'))
    footer = '\n'.join(
        '        <li><a href="%s">%s</a></li>' % (href(name), labels[name])
        for name in ('privacy', 'deletion', 'support', 'imprint', 'other'))
    draft = ('    <p class="draft" role="note">%s</p>\n' % labels['draft']) if DRAFT else ''
    page_title = title if title == 'lifeplanner' else title + ' – lifeplanner'
    robots = '  <meta name="robots" content="noindex">\n' if DRAFT else ''
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'">
  <meta name="referrer" content="no-referrer">
{robots}  <meta name="color-scheme" content="light dark">
  <title>{html.escape(page_title)}</title>
  <link rel="icon" href="{root}assets/logo.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{root}assets/site.css">
</head>
<body>
  <a class="skip" href="#content">{labels['skip']}</a>
  <header class="site">
    <div class="inner">
      <a class="brand" href="{href('start')}"><img src="{root}assets/logo.svg" alt="" width="40" height="40">lifeplanner</a>
      <nav class="main" aria-label="{labels['nav']}">
        <ul>
{nav}
        </ul>
      </nav>
    </div>
  </header>
  <main id="content">
{draft}{body.rstrip()}
  </main>
  <footer class="site">
    <div class="inner">
      <nav aria-label="{labels['footer']}">
        <ul>
{footer}
        </ul>
      </nav>
      <p>{labels['note']}</p>
      <p>{labels['updated']}</p>
    </div>
  </footer>
</body>
</html>
'''


def main():
    check = '--check' in sys.argv
    problems = []
    for out, fragment, title, lang, key in PAGES:
        text = render(out, fragment, title, lang, key)
        target = ROOT / out
        if not DRAFT and 'class="todo"' in text:
            problems.append(out + ': placeholders left although DRAFT is False')
        if check:
            if not target.exists() or target.read_text() != text:
                problems.append(out + ': not rebuilt')
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)
    if problems:
        sys.exit('\n'.join(problems))
    print('%s %d pages' % ('Checked' if check else 'Built', len(PAGES)))


if __name__ == '__main__':
    main()
