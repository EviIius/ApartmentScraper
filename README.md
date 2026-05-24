# Charlotte Apartment Finder

A Charlotte, NC apartment scraper that pulls apartment-focused rental listings
into a filterable frontend backed by SQLite.

The project was adapted from a broader housing scraper. The normal app path is
now apartment-rental-only: API list/export responses filter to `for_rent`,
scrape jobs always request `for_rent`, and broad sale-oriented sources are not
exposed in the UI or `all` source groups.

## Sources

| Source | Method | Rental coverage |
| --- | --- | --- |
| Apartments.com | SeleniumBase UC + placard DOM parsing | Apartments and townhome rentals |
| ApartmentGuide | Plain HTTP with browser fallback | Charlotte apartment listings |
| ForRent.com | Plain HTTP with browser fallback | Charlotte apartment listings |
| Apartment Finder | Plain HTTP with browser fallback | Charlotte apartment listings |
| Rent.com | Plain HTTP with browser fallback | Charlotte apartment listings |
| PadMapper | SeleniumBase UC + shared marketplace parser | Charlotte apartment listings |
| Zumper | SeleniumBase UC + shared marketplace parser | Charlotte apartment listings |

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r backend/requirements.txt
cd backend
python app.py
```

The server starts on <http://localhost:5002> and serves the frontend on the
same origin.

## Scraping

Click **Scrape Now**, choose an apartment source group or individual source,
set a rent range and max pages, then start the scrape.

- **Fast Apartment Sources** runs ApartmentGuide, ForRent.com, Apartment Finder,
  and Rent.com.
- **All Apartment Sources** adds Apartments.com, PadMapper, and Zumper browser
  scrapers.

The status badge polls progress and the grid refreshes when the run finishes.

## API Reference

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/api/listings` | Paginated rental results. Query params include `city`, `bedrooms`, `bathrooms`, `min_price`, `max_price`, `source`, `limit`, and `offset`. |
| `POST` | `/api/scrape` | Start a rental scrape. Body: `{ "source": "all" \| "all_full" \| "apartments" \| "forrent" \| ..., "max_pages": 1-30, "min_price": 0, "max_price": 2500 }`. |
| `GET` | `/api/status` | Current scrape job status. |
| `GET` | `/api/history` | Last 10 scrape runs. |
| `GET` | `/api/cities` | Charlotte-area filter options. |
| `GET` | `/api/export.csv` | Download current rental filter set as CSV. |

## Project Layout

```text
backend/
  app.py            Flask API + static file serving
  scraper.py        Rental source scrapers + dispatcher
  database.py       SQLite CRUD layer
  requirements.txt
  tests/
frontend/
  index.html
  styles.css
  app.js
```

## Notes

- For personal, non-commercial use only.
- SeleniumBase downloads the matching Chromedriver automatically on first
  browser-source run.
- Existing databases may still contain old copied sale rows, but the app's list
  and export endpoints now only return rental rows.

## Running Tests

```bash
cd backend
pytest -q
```
