# MyDeck docs

Public pages for the MyDeck apps (iPhone and Mac), for GitHub Pages:
<https://tuandiep98.github.io/MyDeckDocs/>

| Page | Vietnamese | English |
|---|---|---|
| Home | `/` | `/en/` |
| Support | `/support/` | `/en/support/` |
| Privacy Policy | `/privacy/` | `/en/privacy/` |

`/pair/` is where the QR code in the Mac app leads when a camera reads it (`PAIR` in `content.py`). Apps in
use point to it: do not move it. `/mac/` is where the iPhone app sends people for the Mac app (`GET_MAC`); the
same goes for it.

Once the iPhone app is in the App Store, set `RELEASED` in `home.py`: every page then links to it.

Both apps share these pages; `#iphone` and `#mac` jump to one app's part.

The Mac app is a [release](https://github.com/Tuandiep98/MyDeckDocs/releases) of this repo. The pages link to the
newest one's `MyDeck-Mac.zip`, so a new version needs only a new release with a file of that name
(made by `scripts/release-mac.sh` in the MyDeck repo).

Plain static HTML, no build step on the server. Edit `home.py` (the home
page), `content.py` (support and privacy) or `build.py` (the shared layout), run `python3 build.py`, and commit the generated
files with it. `assets/site.css` styles every page, `assets/home.css` the
home page; `assets/vi` and `assets/en` hold its film and pictures; fonts are Be Vietnam
Pro (SIL OFL, `assets/fonts/OFL.txt`), self-hosted so the pages make no
third-party requests.
