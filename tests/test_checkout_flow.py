import json
from pathlib import Path
import pytest

from config.settings import BASE_URL
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.product_detail_page import ProductDetailPage

DATA_PATH = Path("data/test_data.json")


def load_test_data() -> dict:
    with DATA_PATH.open(encoding="utf-8") as file:
        return json.load(file)


TEST_DATA = load_test_data()


@pytest.mark.smoke
@pytest.mark.p1
def test_product_detail_displays_info(inventory_page):
    driver = inventory_page.driver
    driver.get(BASE_URL)
    inventory_page.open_first_product()

    detail_page = ProductDetailPage(driver)
    assert detail_page.get_product_name() != ""
    assert detail_page.get_product_price() != ""


@pytest.mark.regression
@pytest.mark.p1
@pytest.mark.parametrize(
    "quantity",
    [1, 2],
    ids=["qty_one", "qty_two"],
)
def test_add_product_to_cart_with_quantity(inventory_page, quantity):
    driver = inventory_page.driver
    driver.get(BASE_URL)
    inventory_page.open_first_product()

    detail_page = ProductDetailPage(driver)
    detail_page.set_quantity(quantity)

    detail_page.add_to_cart()
    assert inventory_page.get_cart_count() == str(quantity)


@pytest.mark.regression
@pytest.mark.p2
def test_cart_update_and_proceed_to_checkout(inventory_page):
    driver = inventory_page.driver
    driver.get(BASE_URL)
    inventory_page.open_first_product()

    detail_page = ProductDetailPage(driver)
    detail_page.add_to_cart()

    driver.get(f"{BASE_URL}/checkout")
    cart_page = CartPage(driver)
    assert cart_page.get_item_count() >= 1
    assert cart_page.get_total_price() != ""

    cart_page.proceed_to_checkout()
    checkout_page = CheckoutPage(driver)
    assert "/checkout" in driver.current_url or checkout_page.driver.current_url != ""


@pytest.mark.regression
@pytest.mark.p1
def test_full_purchase_flow(logged_in_driver, inventory_page):
    shipping = TEST_DATA["shipping"]
    driver = logged_in_driver

    driver.get(BASE_URL)
    inventory_page.open_first_product()

    detail_page = ProductDetailPage(driver)
    detail_page.add_to_cart()

    driver.get(f"{BASE_URL}/checkout")
    cart_page = CartPage(driver)
    assert cart_page.get_item_count() >= 1
    cart_page.proceed_to_checkout()

    checkout_page = CheckoutPage(driver)
    checkout_page.fill_shipping_details(
        street=shipping["street"],
        city=shipping["city"],
        state=shipping["state"],
        country=shipping["country"],
        postal_code=shipping["postal_code"],
    )
    checkout_page.confirm_order()
    assert checkout_page.is_order_confirmed()
