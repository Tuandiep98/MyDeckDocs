#!/usr/bin/env python3
"""Builds the MyDeck docs site (GitHub Pages, plain static HTML).

    python3 build.py

Every page exists in Vietnamese (site root) and English (/en/). The words live
in content.py and home.py; this file only lays them out. Links are relative, so the site
works at https://<user>.github.io/MyDeckDocs/ and on a custom domain alike.
"""

from pathlib import Path

import content as C
import home

ROOT = Path(__file__).resolve().parent
SITE = "https://tuandiep98.github.io/MyDeckDocs/"
PAGES = ["home", "support", "privacy"]


def path_of(page: str, lang: str) -> str:
    """The page's folder, relative to the site root, with a trailing slash."""
    prefix = "" if lang == "vi" else "en/"
    return prefix if page == "home" else f"{prefix}{page}/"


def layout(page: str, lang: str) -> str:
    t = C.UI[lang]
    data = C.PAGES[page](lang)
    other = "en" if lang == "vi" else "vi"
    here = path_of(page, lang)

    def up(to: str) -> str:
        return "../" * here.count("/") + to or "./"

    def links(current: bool) -> str:
        return " ".join(
            f'<a href="{up(path_of(p, lang))}"'
            + (' aria-current="page"' if current and p == page else "")
            + f">{t['nav'][p]}</a>"
            for p in PAGES[1:]
        )

    css = f'\n<link rel="stylesheet" href="{up("assets/" + data["css"])}">' if "css" in data else ""
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{code}" href="{SITE}{path_of(page, l)}">'
        for code, l in (("vi", "vi"), ("en", "en"), ("x-default", "en"))
    )
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{data['title']}</title>
<meta name="description" content="{data['description']}">
<link rel="canonical" href="{SITE}{here}">
{alternates}
<meta property="og:title" content="{data['title']}">
<meta property="og:description" content="{data['description']}">
<meta property="og:image" content="{SITE}{data.get('image', 'assets/icon-192.png')}">
<meta name="theme-color" content="#0b0d12">
<link rel="icon" href="{up('assets/favicon.png')}" type="image/png">
<link rel="apple-touch-icon" href="{up('assets/apple-touch-icon.png')}">
<link rel="stylesheet" href="{up('assets/site.css')}">{css}
</head>
<body{f' class="{data["class"]}"' if 'class' in data else ''}>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="top-in">
  <a class="brand" href="{up(path_of('home', lang))}"><img src="{up('assets/icon-192.png')}" alt="" width="34" height="34">MyDeck</a>
  <nav class="nav" aria-label="{t['nav_label']}">{links(True)}<a class="lang" href="{up(path_of(page, other))}" hreflang="{other}" lang="{other}">{t['switch']}</a></nav>
  <a class="button top-get" href="{home.MAC_APP}">{home.DOWN}{home.WORDS[lang]['get'][1]}</a>
</div></header>
{data['body'](up).replace('Wi-Fi', '<span class="nb">Wi-Fi</span>')}
<footer><div class="foot">
  <div><strong>MyDeck</strong><small>{t['tagline']}</small><small>© 2026 {C.OPERATOR}</small></div>
  <nav aria-label="{t['footer_label']}">{links(False)} <a href="mailto:{C.EMAIL}">{C.EMAIL}</a></nav>
</div></footer>
</body>
</html>
"""


def main() -> None:
    for page in PAGES:
        for lang in ("vi", "en"):
            out = ROOT / path_of(page, lang) / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(layout(page, lang), encoding="utf-8")
            print(out.relative_to(ROOT))
    for name, page in (("pair", C.PAIR), ("mac", C.GET_MAC)):
        (ROOT / name).mkdir(exist_ok=True)
        (ROOT / name / "index.html").write_text(page, encoding="utf-8")
    (ROOT / "404.html").write_text(C.NOT_FOUND, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")


if __name__ == "__main__":
    main()
