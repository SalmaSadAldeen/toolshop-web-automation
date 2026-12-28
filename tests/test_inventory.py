import json
from pathlib import Path
import pytest

from config.settings import BASE_URL

DATA_PATH = Path("data/test_data.json")


def load_test_data() -> dict:
    with DATA_PATH.open(encoding="utf-8") as file:
        return json.load(file)


TEST_DATA = load_test_data()


@pytest.mark.smoke
@pytest.mark.p1
def test_products_displayed(inventory_page):
    inventory_page.driver.get(BASE_URL)
    products = inventory_page.get_product_names()

    assert len(products) > 0


@pytest.mark.regression
@pytest.mark.p2
@pytest.mark.parametrize(
    "query",
    TEST_DATA["search_queries"],
    ids=[f"search_{item.lower()}" for item in TEST_DATA["search_queries"]],
)
def test_search_products(inventory_page, query):
    inventory_page.driver.get(BASE_URL)
    inventory_page.search_product(query)
    results = inventory_page.get_product_names()

    assert len(results) > 0
    assert any(query.lower() in name.lower() for name in results)


@pytest.mark.regression
@pytest.mark.p2
def test_cart_count_initially_zero(inventory_page):
    inventory_page.driver.get(BASE_URL)
    assert inventory_page.get_cart_count() == "0"
