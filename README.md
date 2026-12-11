# Wall of Seed Banks

[![Wall of Seed Banks: a world map of the seed banks and gene banks in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-seed-banks/)

**The world's seed banks, gene banks and biobanks on one map and one wall: international vaults, national genebanks, wild plant seed banks, farmers' community seed banks and banks for animal cells, microbes and DNA, with their seed fairs and open days.**

It is a sister of **[Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/)**, **[Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/)**, **[Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/)** and **[Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/)**, made by [Servants of Knowledge](https://servantsofknowledge.in/) and built the same way: one static site, no account, no ads, works offline after the first visit.

## Two layers

- **The world map** (`data/world-seed-banks.json`, built by `tools/world_seed_banks.py`): every item on Wikidata that is a seed bank, gene bank, germplasm bank, seed vault, seed library, biobank, biorepository or culture collection (or a subclass of one, minus human donor banks such as blood and milk banks) and has coordinates, its own or those of the institution it belongs to. Refreshed every Monday by `.github/workflows/world-seed-banks.yml`, which also adds states and cities (`tools/places.py`), photos and websites (`tools/photos.py`) and logos (`tools/logos.py`). It ships empty: the first push to `main` fills it.
- **The wall** (`data/seed-banks.json`, built by `tools/seed_banks.py`): a hand-picked list of 53 places in 32 countries, from NBPGR, ICRISAT, Navdanya, the Deccan Development Society and Beej Bachao Andolan to Svalbard, Kew's Millennium Seed Bank, the Vavilov Institute, the Potato Park, CIMMYT and the Frozen Zoo. Each has a short description, one treasure to look for where there is one, and its seed fairs, open days and ways to take part.

All data work runs in GitHub Actions: the weekly world refresh, logos on wall changes, a weekly copy of wall photos (`photo-copies.yml`) and daily news (`news.yml`).

## Run it

Any static server: `python3 -m http.server` in this folder, then open http://localhost:8000.

## Add a place or an event

Add a row to `A` (or an event to `DAYS`) in `tools/seed_banks.py`, run `python3 tools/seed_banks.py`, and open a pull request. Places added on Wikidata reach the map at the next weekly refresh.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
