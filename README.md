# MyDeck docs

Public pages for the MyDeck apps (iPhone and Mac), for GitHub Pages:
<https://tuandiep98.github.io/MyDeckDocs/>

| Page | Vietnamese | English |
|---|---|---|
| Home | `/` | `/en/` |
| Support | `/support/` | `/en/support/` |
| Privacy Policy | `/privacy/` | `/en/privacy/` |

Both apps share these pages; `#iphone` and `#mac` jump to one app's part.

Plain static HTML, no build step on the server. Edit `content.py` (the words)
or `build.py` (the layout), run `python3 build.py`, and commit the generated
files with it. `assets/site.css` is the one stylesheet; fonts are Be Vietnam
Pro (SIL OFL, `assets/fonts/OFL.txt`), self-hosted so the pages make no
third-party requests.
