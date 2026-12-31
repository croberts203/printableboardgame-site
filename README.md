# Cut & Deal (printableboardgame.com)

The brand name is **Cut & Deal**. The web address stays printableboardgame.com.

Storefront for our print-at-home board games. Last Cast is the first game; more will follow.

## How it works
- Static site on GitHub Pages (branch `main`, folder `/`). Domain DNS is at Squarespace.
- `tools/build.py` writes every HTML page, the sitemap and robots.txt. Edit it, then run `python3 tools/build.py`. Don't edit the HTML by hand.
- `site.css` holds the shared look. `site.js` holds prices, checkout links and the contact email.

## Add a game
1. Add an entry to `GAMES` in `tools/build.py` and write its page with `page(...)`, following `last-cast.html`.
2. Add its pictures to `img/` and its free rulebook to `files/`.
3. Add a line for it in `STORE` in `site.js`. A buy button says "On sale soon" until its `url` is filled in.

## Google
- When a game's checkout link goes into `site.js`, run the build: its product tags (price, in stock) and its place in search appear by themselves.
- Coming soon pages with no rules written up yet are kept out of Google (`inseo` in `tools/build_rules.py`) but still show on the shelf.

## Companion app (`app/`)
- Lives at printableboardgame.com/app/. Free and optional: every game must play fully on paper. No purchases inside the app.
- One app for all games. `app/lastcast.js` holds the Last Cast rules and scoring, `app/app.js` the screens. `tools/build.py` doesn't touch this folder.
- After any change to `app/`, raise `VERSION` in `app/sw.js`, or phones keep the old copy. New files also go in its `FILES` list.
- Test the scoring with `node tools/test-lastcast.js`.
- It isn't linked from the store yet. To launch, remove the `noindex` line in `app/index.html` and link to it.

## Rules
- This repository is public. Never add paid game files here. The checkout service delivers them.
- Every game promises clear rules with an example turn, all pieces on paper, cards with or without backs, and a personal-use license.

## Still to do
- Turn on GitHub Pages: Settings > Pages > Branch `main`, folder `/ (root)`, then Enforce HTTPS.
- Done: contact email is set in `site.js`. Last Cast checkout is live: https://payhip.com/b/uY4LC

## Putting a game on sale
Paste its Payhip link into `site.js` STORE, add its text to `tools/sale_data.py`, a picture of the pages to `img/print/<slug>.jpg`, then run `python3 tools/build.py`. The game gets a product page at `<slug>.html`, moves to the front of the shelf and of the app, and `soon-<slug>.html` forwards to it.
