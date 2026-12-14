# SEO article queue

The SEO Writer agent takes the first unchecked topic, writes it to `content/blog/<slug>.md`, runs `python3 tools/seo/build.py`, opens a pull request, and ticks the box in the same PR. Jared merges. Topics are ordered by how winnable they are for a two-page site; re-order freely. One topic per PR.

Rules for every article: the `answer` field is a two-sentence direct answer; every H2 opens with its answer; product facts only from `content/brand.json`; no competitor prices or specs; planting dates always say "confirm with your county extension office"; 900 to 1,400 words; 4 to 6 FAQ items; link to at least two existing pages.

## Ring 1: kit and buying intent
- [x] `housewarming-gift-for-a-gardener` Housewarming gifts for a new gardener (gift intent, pairs with the gift guide) (drafted 2026-11-02, live /blog/housewarming-gift-for-a-gardener/)
- [x] `seed-kit-for-kids` The best seed kit for kids: what makes a vegetable kit work for a child (fast crops, big seeds, forgiving varieties) (drafted 2026-11-02, live /blog/seed-kit-for-kids/)
- [x] `stocking-stuffers-for-gardeners` Stocking stuffers and small gifts for gardeners under $25 (seasonal, publish by mid-November) (drafted 2026-11-04, live /blog/stocking-stuffers-for-gardeners/)
- [x] `vegetable-garden-seed-kit-what-to-look-for` What to look for in a vegetable garden seed kit (7 checks: variety count, seed count per packet, germination printed, guide quality, non-GMO/open-pollinated, container-friendly, gift-ready)
- [x] `how-many-seeds-are-in-a-seed-packet` How many seeds are in a seed packet? (by crop, with a table; why kits with 100 seeds per packet are enough for a home garden) (drafted 2026-11-13, live /blog/how-many-seeds-are-in-a-seed-packet/)
- [x] `non-gmo-vs-heirloom-vs-organic-seeds` Non-GMO vs heirloom vs organic seeds: what the labels actually mean (and which matter for a home garden) (drafted 2026-11-16, live /blog/non-gmo-vs-heirloom-vs-organic-seeds/)
- [x] `apartment-vegetable-garden-from-seed` moved to the daily City Apartment Growing series (content/seo/apartment-series.md, Jared Nov 3 2026); do not write it from this queue. Skip any topic here that a series topic covers.

## Ring 2: beginner questions
- [x] `easiest-vegetables-to-grow-from-seed` covered by /blog/best-vegetable-seeds-for-beginners/ (ranked table of the easiest crops from seed)
- [x] `do-seeds-expire` Do seeds expire? How long seeds last by crop and how to store them (drafted 2026-11-18, live /blog/do-seeds-expire/)
- [x] `how-deep-to-plant-seeds` How deep to plant vegetable seeds (the 2-to-3-times rule, table by crop) (drafted 2026-11-20, live /blog/how-deep-to-plant-seeds/)
- [x] `why-are-my-seeds-not-germinating` Why your seeds are not germinating: 9 causes and fixes (drafted 2026-11-23, live /blog/why-are-my-seeds-not-germinating/)
- [x] `direct-sow-vs-transplant` covered by /blog/when-to-start-seeds-indoors/ (its section on which seeds to sow straight in the ground covers all ten varieties)
- [x] `how-to-harden-off-seedlings` covered by /blog/start-indoors-move-to-balcony/ (10-day hardening schedule) and /blog/when-to-start-seeds-indoors/
- [x] `how-much-sun-do-vegetables-need` How much sun vegetables need (full sun, part sun, what grows on a north-facing balcony) (drafted 2026-11-25, live /blog/how-much-sun-do-vegetables-need/)
- [x] `how-to-grow-tomatoes-from-seed` How to grow tomatoes from seed (Floradade as the worked example) (drafted 2026-11-27, live /blog/how-to-grow-tomatoes-from-seed/)
- [x] `how-to-grow-carrots-from-seed` How to grow carrots from seed (why they are slow to germinate, thinning) (drafted 2026-11-30, live /blog/how-to-grow-carrots-from-seed/)
- [~] `how-to-grow-kale-from-seed` How to grow Red Russian kale from seed, spring and fall (drafted 2026-12-02, parked in content/blog/_pending/ awaiting Jared's approval)
- [~] `how-to-grow-spinach-from-seed` How to grow spinach from seed without it bolting (drafted 2026-12-04, parked in content/blog/_pending/ awaiting Jared's approval)
- [x] `how-to-grow-cucumbers-from-seed` covered by /blog/cucumbers-on-a-balcony-railing-trellis/ (sowing, trellis, pollination and harvest from seed)
- [~] `how-to-grow-beets-from-seed` How to grow Chioggia beets from seed (one seed is a cluster) (drafted 2026-12-14, parked in content/blog/_pending/ awaiting Jared's approval)
- [ ] `how-to-grow-peppers-from-seed` How to grow Anaheim peppers from seed (heat and patience)
- [ ] `how-to-grow-eggplant-from-seed` How to grow Black Beauty eggplant from seed
- [ ] `how-to-grow-melons-from-seed` How to grow honeydew melons from seed in a home garden
- [ ] `how-to-grow-turnips-from-seed` How to grow Purple Top turnips from seed (fast fall crop)
- [ ] `fall-vegetable-garden-from-seed` Planting a fall vegetable garden from seed: the cool-season five
- [ ] `what-to-plant-in-november` What to plant in November by region (refresh monthly: one page per month, `what-to-plant-in-<month>`)
- [ ] `seed-starting-supplies-you-actually-need` Seed starting supplies you actually need (and the ones you don't)
- [ ] `raised-bed-vegetable-garden-from-seed` Planning a first raised-bed garden from seed (4x4 layout using the ten varieties)
- [ ] `companion-planting-for-beginners` Companion planting for the ten most common home vegetables (keep claims conservative)
- [ ] `how-to-save-seeds-from-open-pollinated-vegetables` How to save seeds from open-pollinated vegetables (why open-pollinated matters)

## Ring 3: place and time (beyond the 50 state pages)
- [ ] `when-to-plant-vegetables-by-usda-zone` When to plant vegetables by USDA zone (zones 3 to 10, one table)
- [ ] `last-frost-date-explained` What a last frost date is and how to find yours
- [ ] `vegetable-planting-calendar-northeast` Northeast vegetable planting calendar (NY, NJ, CT, MA, PA)
- [ ] `vegetable-planting-calendar-southeast` Southeast vegetable planting calendar (FL, GA, SC, NC)
- [ ] `vegetable-planting-calendar-texas-and-southwest` Texas and Southwest planting calendar
- [ ] `vegetable-planting-calendar-california` California planting calendar by region
- [ ] `vegetable-planting-calendar-midwest` Midwest planting calendar
- [ ] `vegetable-planting-calendar-pacific-northwest` Pacific Northwest planting calendar

## Ring 4: category and authority
- [ ] `how-to-choose-a-seed-company` How to choose a seed company: 8 questions to ask (germination testing, Safe Seed Pledge, packed-for dates, variety info, support)
- [ ] `seed-packet-anatomy` Anatomy of a seed packet: every line explained
- [ ] `history-of-seed-packets` A short history of the seed packet in America (link-worthy, pitch to garden writers)
- [ ] `germination-rates-by-vegetable` Typical germination rates by vegetable (table with ranges and the federal minimum standards, cite the eCFR)
