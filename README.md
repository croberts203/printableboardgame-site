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

## Rules
- This repository is public. Never add paid game files here. The checkout service delivers them.
- Every game promises clear rules with an example turn, all pieces on paper, cards with or without backs, and a personal-use license.

## Still to do
- Turn on GitHub Pages: Settings > Pages > Branch `main`, folder `/ (root)`, then Enforce HTTPS.
- Done: contact email is set in `site.js`. Last Cast checkout is live: https://payhip.com/b/uY4LC
