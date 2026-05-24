"""Unit tests for rental scraper helpers."""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from scraper import (
    SCRAPE_SOURCES,
    _parse_apartments_placards,
    _parse_cl_housing,
    _parse_marketplace_html,
    scrape_charlotte_rentals,
)


def test_parse_cl_housing_extracts_beds_and_baths():
    assert _parse_cl_housing("2br 1.5ba - 900ft2") == ("2", "1.5")


def test_parse_cl_housing_returns_blanks_when_missing():
    assert _parse_cl_housing("available now") == ("", "")


def test_parse_apartments_placards_returns_rental_rows():
    html = """
    <article class="placard" data-url="https://www.apartments.com/demo">
      <a class="js-placardTitle">The Tryon</a>
      <div class="property-address">1100 Falls Creek Ln, Charlotte, NC 28209</div>
      <div class="bedRentBox">
        <span class="bedTextBox">1 Bed</span>
        <span class="priceTextBox">$1,425</span>
      </div>
      <div class="bedRentBox">
        <span class="bedTextBox">2 Beds</span>
        <span class="priceTextBox">$1,875</span>
      </div>
    </article>
    """
    rows = _parse_apartments_placards(html, "2026-05-24T12:00:00+00:00", set())

    assert len(rows) == 1
    row = rows[0]
    assert row["source"] == "apartments"
    assert row["listing_type"] == "for_rent"
    assert row["property_type"] == "apartment"
    assert row["price"] == "1425"
    assert row["bedrooms"] == "1"
    assert row["city"] == "charlotte"
    assert row["zip"] == "28209"


def test_parse_marketplace_html_extracts_apartment_card():
    html = """
    <article class="property-card">
      <a href="/apartments/charlotte-nc/sample">The Sample Flats</a>
      <p>$1,425+ 1 Bed 1 Bath 750 Sq Ft</p>
      <p>123 Camden Rd, Charlotte, NC 28203</p>
    </article>
    """
    rows = _parse_marketplace_html(
        html=html,
        source="forrent",
        base_url="https://www.forrent.com",
        scraped_at="2026-05-24T12:00:00+00:00",
        seen_urls=set(),
    )

    assert len(rows) == 1
    row = rows[0]
    assert row["source"] == "forrent"
    assert row["listing_type"] == "for_rent"
    assert row["property_type"] == "apartment"
    assert row["price"] == "1425"
    assert row["bedrooms"] == "1"
    assert row["bathrooms"] == "1"
    assert row["sqft"] == "750"
    assert row["zip"] == "28203"
    assert row["url"] == "https://www.forrent.com/apartments/charlotte-nc/sample"


def test_active_sources_are_apartment_focused():
    assert set(SCRAPE_SOURCES) == {
        "apartments",
        "apartmentguide",
        "forrent",
        "apartmentfinder",
        "rent",
        "padmapper",
        "zumper",
    }


def test_scrape_charlotte_rentals_forces_rent_type(mocker):
    redfin = mocker.patch("scraper.scrape_redfin_charlotte", return_value=[])

    scrape_charlotte_rentals("redfin", listing_type="for_sale", max_pages=1)

    assert redfin.call_args.args[:2] == ("for_rent", 1)
