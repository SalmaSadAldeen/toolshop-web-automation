import pytest

from config.settings import BASE_URL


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
    ["Pliers", "Hammer"],
    ids=["search_pliers", "search_hammer"],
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
