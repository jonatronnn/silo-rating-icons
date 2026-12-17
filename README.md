# Silo Rating Icons (userscript)

Swaps the plain-text rating marks in the Silo web player ("IMDb 8.5", "RT 93%")
for each site's logo, and adds the ratings Silo leaves out.

![Three rows: the official logos, the alternative logos, and the optional badges (Top 250 as an icon with its rank and as a #N badge, Certified Fresh, Verified Hot and Metacritic Must-Watch)](screenshots/ratings.png)

## Features

- **Logos for every rating:** IMDb, TMDB, Rotten Tomatoes (critics and
  audience), Metacritic, Letterboxd, Trakt and TVDB, on title pages, the home
  hero, Watch Together and poster card badges.
- **Rotten Tomatoes by score:** a red tomato at 60% or more and a green splat
  below; for audience scores, an upright popcorn bucket or a spilled one.
- **More ratings:** Silo shows at most three ratings per title. The script
  adds the rest your server has (see [More ratings](#more-ratings)).
- **Per-rating icons and sizes:** each rating can show its official logo
  (default), an alternative icon (the ones mdblist.com uses), plain text, or
  nothing, at its own size.
- **Optional badges, off by default:** RT Certified Fresh (75%+), RT Verified
  Hot (90%+), Metacritic Must-See for films and Must-Watch for TV (81+), with
  editable thresholds.
- **IMDb Top 250 rank, off by default:** beside the IMDb rating of titles on
  IMDb's Top 250 movies or TV chart, either an IMDb-style "Top 250" icon
  followed by "#N", or a "#N" badge, at its own size.
- **Settings panel** for all of the above, saved per browser and server.
- **Auto-updates** through Tampermonkey.

## Settings

<img src="screenshots/panel.png" alt="The settings panel" width="360">

Hover over a title page's ratings and click the gear that appears, or press
**Alt+Shift+R** anywhere in Silo. The panel lets you:

- change the overall icon size (0.8x to 3x the text size),
- for each rating (IMDb, TMDB, RT critics, RT audience, Metacritic,
  Letterboxd, Trakt, TVDB), pick **official** (the site's own logo),
  **alternative** (the icons in the Reception section of mdblist.com's title
  pages),
  plain **text**, or **hidden**, and set that icon's own size (0.3x to 3x the
  overall size). The official IMDb and TMDB logos start at 0.9x and
  Letterboxd's at 0.8x so they sit level with the round icons; the
  alternatives start at 1x. For TMDB, "Silo" keeps Silo's own wide TMDB
  logo. The alternatives have no spilled popcorn or Must-See badge, so those
  keep the official artwork,
- turn on the Certified Fresh, Verified Hot and Metacritic Must-See badges
  (off by default) and change the score they start at (75%, 90% and 81),
- turn on the IMDb Top 250 rank (off by default), pick its look ("Top 250"
  icon + #N, or a #N badge) and set its size. It's always the height of the
  official IMDb logo, times its own size.

Changes apply right away and are saved in this browser, for this Silo server
address. The panel isn't in Tampermonkey's menu: that needs a permission that
moves the script out of the page, and then it couldn't read the extra ratings.

## More ratings

Silo's title pages show three ratings at most: IMDb, TMDB, then the first
extra source an admin ticked. The script adds the rest of the ticked sources
to the same row: RT, RT Audience, Metacritic, Letterboxd, Trakt and TVDB, each
with its logo. It reads them from the data the page already downloads, so it
needs no sign-in or API key of its own. Change the order, or leave sources
out, in `CONFIG.moreRatings`. Set it to `[]` to turn this off.

Metacritic, Letterboxd and Trakt scores come from the
[**Extra Ratings** plugin](https://github.com/jonatronnn/silo-extra-ratings). Admin accounts see every stored source, even
ones not ticked in Settings, so `moreRatings` is what decides what shows for
them.

## Why a userscript and not a Silo plugin

Silo plugins run on the server as separate processes (metadata providers,
sign-in, notifications, scheduled tasks and so on). They can serve their own
pages, but they can't add CSS or JavaScript to the web player. Silo also
removed its custom CSS setting, and its code says rating marks are always
plain text, apart from the TMDB logo. So the only place to change the icons is
in your browser.

## Install

1. Install the **Tampermonkey** extension (Chrome, Edge, Firefox, Safari).
   Violentmonkey works too.
2. Open [silo-rating-icons.user.js](https://raw.githubusercontent.com/jonatronnn/silo-rating-icons/main/silo-rating-icons.user.js)
   and click **Install** in the Tampermonkey tab that appears. Tampermonkey
   checks this address for updates, so new versions arrive on their own.
3. Optional: change the two `@match` lines (Tampermonkey > the script >
   Settings > User matches, so an update doesn't undo it) to your server's address, for
   example `// @match http://192.168.1.50:8080/*`. The script checks that a
   page is Silo before it does anything, so you can skip this step.
4. Reload Silo in your browser.

Chrome only: if nothing happens, go to `chrome://extensions`, open
Tampermonkey's **Details** and turn on **Allow User Scripts**. Recent Chrome
versions need this switch.

## Notes

- **Rotten Tomatoes only appears if your server has it.** Silo shows RT scores
  only when a metadata plugin supplies them (for example the MDBList plugin,
  or `.nfo` files) and an admin turns the source on under the rating sources
  setting.
- **Certified Fresh (optional, off by default):** Silo doesn't record whether
  RT actually certified a title, so when you turn the badge on it shows at
  75% or more. RT's real rule is 75% plus a minimum number of reviews, so this
  is close but not exact, and RT asks that the badge mark only titles it
  certified. Turn it on and change the score in the settings panel, or set
  `certifiedFresh: true` and `certifiedFreshAt` in the CONFIG block.
- **Verified Hot (optional, off by default):** Silo doesn't know whether RT
  gave a title the badge, or whether its audience score counts only verified
  ticket buyers, so when you turn it on it shows at 90% or more. Turn it on in
  the settings panel, or set `verifiedHot: true` and `verifiedHotAt` in the
  CONFIG block.
- **Metacritic Must-See (optional, off by default):** Metacritic gives
  Must-See (films) and Must-Watch (TV) to titles with a Metascore of 81 or
  more from at least 15 critics. Silo doesn't know the number of reviews, so
  when you turn it on the badge shows at 81 or more. Turn it on and change
  the score in the settings panel, or set `mustSee: true` and `mustSeeAt` in
  the CONFIG block.
- **IMDb Top 250 (optional, off by default):** title pages of films and
  shows on IMDb's Top 250 charts get their rank next to the IMDb rating. By
  default it's a "Top 250" icon drawn like the IMDb logo (the same height,
  black Impact type on IMDb yellow, the text centred both ways) followed by "#N" in the same text as the scores; or pick a single
  "#N" badge in the IMDb style. It has its own size setting and links to the
  chart. The ranks are in `data/imdb-top250.json` in
  this repository. A GitHub Action refreshes it every day from public MDBList
  lists that copy IMDb's two charts, and the script caches it for a day. It's
  the only thing the script downloads, and only once this option is on.
- **Where the logos come from.** They're built into the script, so no logo
  loads from other sites (the Top 250 ranks are the only download). A copy of
  each is in `icons/`, and the alternatives in `icons/mdblist/`.
  - IMDb: IMDb's official brand toolkit (brand.imdb.com), the wordmark set on
    IMDb gold.
  - RT fresh and splat: Apple's TVML docs (the `tomato-fresh` and
    `tomato-splat` icons). I removed the white backgrounds.
  - RT Certified Fresh: the badge with text that RT's own site draws. The file
    comes from the NuvioMobile project on GitHub and is byte-identical to RT's.
  - RT Verified Hot: the badge RT's own site draws. The file comes from the
    Letterboxd-Extras project on GitHub, and I checked it renders the same as
    RT's, pixel for pixel.
  - RT audience popcorn (upright and spilled): the icons RT's own site draws
    now. The files come from the Letterboxd-Extras project on GitHub; I
    cropped their empty edges.
  - Metacritic and Letterboxd: Wikimedia Commons.
  - TMDB: TMDB's official logos page (the `blue_square_1` version).
  - Trakt and TVDB: the dashboard-icons project on GitHub. Neither company
    offers a public download.
  - Metacritic Must-See and Must-Watch: Metacritic's own badge images.
  - Alternative icons: MDBList's rating icons (mdblist.com/static/ratings/).
- **Swapping an icon:** put your own image URL in `CONFIG.icons`, for example
  `trakt: "https://…/trakt.svg"`.
- **Other languages:** card badges translate the "RT Audience" label. If your
  UI isn't in English, add your language's label to `CONFIG.extraMarks`.
- This only changes the web player. The Android, Apple and Roku apps are
  native apps, and a userscript can't reach them.

## Changes

- **1.12.0:** the Top 250 icon and "#N" badge are drawn as a small SVG sized
  to the text's measured outline, so the text sits exactly in the middle,
  top to bottom and side to side, in every browser. The "#N" badge text is
  a little smaller.
- **1.11.3:** a little more yellow under the p of the "Top 250" icon, so it
  isn't cut off. New screenshots.
- **1.11.2:** the Top 250 icon reads "Top 250" rather than "TOP 250".
- **1.11.1:** the TMDB option "Silo's logo" is now called "Silo".
- **1.11.0:** the official RT audience popcorn is now RT's current upright
  and spilled icons, so it differs from the alternative one (they were the
  same file before). The Top 250 icon and "#N" badge are exactly as tall as
  the official IMDb logo (times their own size), with the text filling them
  like the IMDb wordmark, so there's less yellow around it. The icon choices
  now read "Official" and "Alternative".
- **1.10.0:** Top 250 can show an IMDb-style "Top 250" icon plus "#N" (the
  new default) or the "#N" badge, with its own size. Official IMDb and TMDB
  logos default to 0.9x and Letterboxd to 0.8x. "MDBList icon" is now called
  "Alternate", and each choice keeps its own size.
- **1.9.0:** each rating has its own icon choice (official, MDBList, text or
  hidden) and its own size, replacing the single style switch (an MDBList
  choice from 1.8 carries over). The Top 250 rank now reads "#N" in the IMDb
  logo's style.
- **1.8.1:** the MDBList style now also uses MDBList's TMDB logo and Verified
  Hot popcorn.
- **1.8.0:** optional IMDb Top 250 rank, with a daily rank file in this repo.
- **1.7.0:** optional Metacritic Must-See / Must-Watch badge; MDBList icon
  style.
- **1.6.2:** RT Certified Fresh and Verified Hot badges are off by default.
- **1.6:** settings panel (gear or Alt+Shift+R).
- **1.3:** adds the ratings past Silo's three-per-title limit.

## Releasing

Bump `@version` in the script and add a line for it under Changes, push, then
run **Actions > Release > Run workflow**. It publishes a release tagged
`v<version>` with the script attached and that version's Changes line as the
notes. Installed copies update from `main` either way.

## Licence and trademarks

The code is MIT licensed, see [LICENSE](LICENSE).

IMDb, Rotten Tomatoes, Certified Fresh, Verified Hot, Metacritic, Must-See,
Must-Watch, Letterboxd, Trakt, TheTVDB, TMDB and MDBList names and logos are trademarks of their respective
owners. They're included only to label each rating, aren't covered by the MIT
licence, and this project isn't affiliated with or endorsed by any of them.
If you own one of these marks and want it removed, open an issue and it will
be taken out.

This script doesn't use the TMDB API itself, but in TMDB's words for the
ratings Silo gets from it: this product uses the TMDB API but is not endorsed
or certified by TMDB.

### Logo credits

- IMDb: [IMDb brand toolkit](https://brand.imdb.com).
- TMDB: [TMDB logos page](https://www.themoviedb.org/about/logos-attribution), unmodified.
- Rotten Tomatoes fresh tomato and splat: Apple's TVML documentation.
- Rotten Tomatoes Certified Fresh badge: via
  [NuvioMobile](https://github.com/NuvioMedia/NuvioMobile) (GPL-3.0). Verified
  Hot badge and the audience popcorn (upright and spilled): via
  [Letterboxd-Extras](https://github.com/duncanlang/Letterboxd-Extras) (MIT). The artwork itself is Rotten Tomatoes'; those projects' licences don't
  cover it.
- Metacritic and Letterboxd: Wikimedia Commons, where
  they're tagged public domain (too simple for copyright) but trademarked.
- Metacritic Must-See and Must-Watch badges: Metacritic's own badge images,
  resized.
- Alternative icons: the rating icons [MDBList](https://mdblist.com) shows
  on its title pages. MDBList's terms say nothing about reusing
  them, and the logos in them still belong to each site.
- Trakt and TVDB: [dashboard-icons](https://github.com/homarr-labs/dashboard-icons)
  by homarr-labs (Apache-2.0 for the project; the logos stay their owners').
