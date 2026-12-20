# Stories — Release Queue

Dave's program (set Nov 15, 2026): develop every story on the outline, stockpile the
finished ones, and release ONE every Sunday as the featured weekend read about the
history of the area — published here in the Stories collection and featured in the
Fiddletown Gazette.

## How a release works (Sunday, ~7:00 AM PT)
1. Take the next story below whose status is READY (built and converted, not yet released).
2. Publish it: its folder goes live in this repo, a card is added at the top of
   `index.html`, its outline entry flips to Published with a "Read it" link, and
   README.md's story list gains it. Commit + push, then verify the served copy.
2b. PLACE LINKS (Dave's feature, Dec 15, 2026): before the story goes live, scan
   its text for places that have records in the Places database (locations table)
   and link the first substantive mention of each to its Places detail page
   (https://places.fiddletowngazette.com/?place=<slug>#/place/<slug>) with
   tools_link_places.py — distinctive named places only (sites, businesses,
   landmarks, natural features), never bare town names or people, one link per
   place per story. NEVER put a Places link inside an interactive control (a
   tab button, pill, or toggle): if a place's first mention falls inside a
   tabbed/stepped widget, the tab itself stays plain and the link goes in the
   panel content that appears when the tab is selected (Dave's ruling,
   2026-12-20, on Cook's Station's road widget). Then flip the story's status in tools_build_place_index.py's
   SCHEDULE, rerun it, and commit story-place-index.json with the release: the
   index feeds the Stories section Events Buddy renders on each place's detail
   page (published stories only).
3. Send the Fiddletown Gazette desk the story's URL to feature as Sunday's weekend read.
4. Mark it RELEASED with the date, and report to Dave in the main chat — including
   how many READY stories remain in the stockpile. If none are READY, publish nothing
   and tell Dave the stockpile is empty.

Statuses: QUEUED (not built) · BUILDING · READY (stockpiled) · RELEASED (date).

## Already out (pre-series, published Nov 15, 2026)
- The Kit Carson Story — RELEASED Nov 15, 2026 (featured in the Gazette at Dave's ask)
- The Snowshoe Thompson Story — RELEASED Nov 15, 2026

## Release order
| Sunday | Story | Status |
|---|---|---|
| Nov 22, 2026 | — (Gazette featured The Snowshoe Thompson Story, already published Nov 15) | — |
| Nov 29, 2026 | The Mormon Emigrant Trail | RELEASED Nov 29, 2026 — page restored from the stash at ~/workspace/projects/stories-stockpile/mormon-emigrant-trail/index.html (it was briefly published Nov 22, then pulled at Dave's direction the same morning, so Nov 29 is its first release) |
| Dec 6, 2026 | Sutter's Fort | RELEASED Dec 6, 2026 |
| Dec 13, 2026 | José María Amador | RELEASED Dec 13, 2026 |
| Dec 20, 2026 | Cook's Station | RELEASED Dec 20, 2026 |
| Dec 27, 2026 | Ham's Station | READY (stockpiled at ~/workspace/projects/stories-stockpile/ham-s-station/) |
| Jan 3, 2027 | The Oldest Vines | READY (stockpiled at ~/workspace/projects/stories-stockpile/oldest-vines/) |
| Jan 10, 2027 | The Great Immigration (Italian & European influx) | READY (stockpiled at ~/workspace/projects/stories-stockpile/great-immigration/) |
| Jan 17, 2027 | The Donner Party | READY (stockpiled at ~/workspace/projects/stories-stockpile/donner-party/) |
| Jan 24, 2027 | The Bear Flag Revolt | READY (stockpiled at ~/workspace/projects/stories-stockpile/bear-flag-revolt/) |
| Jan 31, 2027 | The Mexican-American War in California | READY (stockpiled at ~/workspace/projects/stories-stockpile/mexican-american-war/) |
| Feb 7, 2027 | Kearny's Army of the West | READY (stockpiled at ~/workspace/projects/stories-stockpile/kearny-s-army-of-the-west/) |
| Feb 14, 2027 | The Palace at 76 Main — the Sutter Creek Palace Hotel & Buffalo Chips | READY (stockpiled at ~/workspace/projects/stories-stockpile/the-palace-at-76-main/) |
| Feb 21, 2027 | Buena Vista Store & Saloon | READY (stockpiled at ~/workspace/projects/stories-stockpile/buena-vista-store-saloon/) |

After these: the rest of the outline, sequenced by theme — the Carson road stories,
people of the pass, gold, the mines, the First People, immigrants, towns, land &
water, wine, and the passes series. Full list: outline/index.html (also at
https://davedellaquila.github.io/stories/outline/).

## Planned — slot to be set
- **The Dry Creek Bridge (the Cecil Bridge crossing), Cook Road, Ione** —
  added at Dave's direction Nov 27, 2026 (he spotted a "That California
  Feeling" Facebook post about it). Status: PLANNED (not built). Slot: to be
  set (Feb 28, 2027 onward).
  - Arc: the privately built wooden Cecil Bridge over Dry Creek → August
    1895, Amador County's Board of Supervisors advertises for bids → the San
    Francisco Bridge Company wins with a 126-foot steel truss at $4,375,
    beating its own cheaper 161-foot steel-and-iron trestle offer at $3,375 →
    the board accepts the finished bridge in special session Nov 16, 1895,
    with payment authorized only once the county Bridge Fund could cover it →
    the bridge as built: a 126-foot pin-connected Pratt through truss
    carrying Cook Road (federal record HAER CA-172; the Library of Congress
    calls it the oldest known unmodified metal truss bridge in California
    erected by the San Francisco Bridge Company, National Register-eligible
    under Criterion C) → photographed for HAER by Ed Anderson in 1995.
  - Open question for the research pass: HistoricBridges.org lists the Cook
    Road bridge as replaced ca. 1995 ("lost") — the 1995 HAER documentation
    may have been the record made before replacement. Confirm what stands at
    the crossing today before print; if the truss is gone, the ending is
    "the bridge they photographed before it came down."
  - Sources/leads: HAER CA-172 record + the 20 HAER photographs (public
    domain, Wikimedia Commons / Library of Congress); Amador County Board of
    Supervisors minutes, Aug–Nov 1895; the "That California Feeling" post
    (Nov 20, 2026) that surfaced it.

- **Jesús María** — flagged by Dave Nov 27, 2026 as a possible story; checked
  the same day: NOT previously on the outline or in this queue (its only
  fleet mention was a Social Media Buddy post about Jesus Maria Road as a
  motorcycle ride, Nov 25, 2026). Status: PLANNED (not built). Slot: to be
  set.
  - Arc (to be firmed up in research): the Calaveras County mining camp on
    Jesús María Creek, off Jesus Maria Road between Mokelumne Hill and San
    Andreas — a Gold Rush camp with a notably Mexican and Latin American
    founding population, named for Jesús María; what remains today is a
    quiet creek valley, scattered ruins and a cemetery — a "town that
    vanished" story in the land & water / towns theme.
  - Sources/leads: Calaveras County archives and historical society;
    Thompson & West / county histories; the markers database's Calaveras
    records for the camp and its cemetery; a site visit for photographs.

- **The Palace at 76 Main — the Sutter Creek Palace Hotel & Buffalo Chips** —
  added at Dave's direction Nov 23, 2026 ("let's plan on doing a story on this
  building"). Status: READY (built Dec 13, 2026; stockpiled at ~/workspace/projects/stories-stockpile/the-palace-at-76-main/). Slot: **Sun Feb 14, 2027** — Dave
  picked "after Feb 7, in order" on Nov 23, 2026.
  - Arc: 1860s livery stable & store on the site → the 1870s saloon era (saloon
    and bordello; the lot's heritage banner recounts it) → the wooden Palace
    Hotel building of 1896 → the modern café era, lastly Buffalo Chips, a
    Main Street fixture and a local's pick → the building lost to fire (CONFIRMED during the
    Dec 13, 2026 build: the fire was in the wee hours of October 11, 2024 —
    Ledger Dispatch letter, Sutter Creek Police notice, and Jackson City
    Council minutes of Oct 14, 2024; the final tenant was Sutter Greek, and
    no Fire District incident report was obtainable, cause undetermined) → today: a fenced, empty lot on Main Street with
    heritage banners on the fence telling the site's story.
  - Sources/leads: Dave's Apple Maps Look Around photo of the lot and banners
    (Nov 23, 2026, ~/workspace/user/media_library/image/image-f9e4287f.png —
    the right-hand banner's text is legible and quotes well; the left "Sutter
    Creek Palace" banner is partly legible, names/dates to confirm); the
    locations database's HMdb marker records for Sutter Creek; Ledger Dispatch
    archives for the fire; Sutter Creek Fire Protection District for the
    incident date; a close-up photo trip for the banners would firm up the
    left banner's names and dates.

- **Buena Vista Store & Saloon** — added at Dave's direction Nov 23, 2026
  ("let's add a story for the buena vista store and saloon"), the same day he
  tipped it into the burger guide ("a good burger"). Status: READY (built
  Dec 13, 2026; stockpiled at ~/workspace/projects/stories-stockpile/buena-vista-store-saloon/).
  Slot: **Sun Feb 21, 2027**, in order after the Palace story.
  - Arc: a general store built in 1850 in Lancha Plana → Chinese miners
    discover gold beneath its foundation → the store is moved six miles to
    the Buena Vista crossroads (Buena Vista Rd × Jackson Valley Rd, near
    Ione), its Georgia pine rafters having come "round the horn" → the
    stone-front store at the crossroads, plaque by the Native Sons of the
    Golden West (1973) → the Gomez family era → still a working store,
    saloon, and kitchen today: the Buena Vista Burger, famous Friday
    tri-tip sandwiches, and an annual chili cook-off that was already in
    its 32nd running by 2009.
  - Sources/leads: the locations database's HMdb records — marker 10189
    (Buena Vista Store) and marker 101437 (Buena Vista) — including the
    store's address, 5864 Buena Vista Rd, Ione; the building's two plaques
    (text partly captured in a 2026 Facebook photo set of the store — a
    close-up photo trip would firm up the wording); Lancha Plana history
    for the move; Ledger Dispatch archives for the chili cook-off years;
    the Gomez family, named on the plaque as current owners.

- **Plasse's Resort** — added at Dave's direction Dec 6, 2026 ("let's add
  the resort to the list of stories to write about"). Status: PLANNED (not
  built). Slot: to be set — a natural fit in the Carson road sequence,
  after the Cook's Station (Dec 20) and Ham's Station (Dec 27) stories.
  - Arc: French immigrant Ramon Pierre Plasse settles at the south end of
    Silver Lake in 1853, on the Carson Emigrant Trail → his homestead
    becomes a way station and then a resort serving the pass traffic →
    recognized as one of the oldest campgrounds in the United States →
    still operating today, seasonally (early June to mid-September):
    camping and RV sites, equestrian sites, a general store, the Thunder
    Mountain Restaurant, and boat rentals on Silver Lake at ~7,200 ft.
  - Sources/leads: carsonpass.com's Silver Lake page (Plasse history and
    dates); the resort's own site (plassesresort.com) and its history
    material; Amador County histories for the Plasse homestead and the
    emigrant-trail years; a summer site visit for photographs (the resort
    is closed in winter).
