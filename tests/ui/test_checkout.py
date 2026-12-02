import pytest
from playwright.sync_api import expect

from framework.business import UiActor
from framework.domain import Customer, OrderSummary
from framework.ui.pages import (
    CartPage,
    CheckoutCompletePage,
    CheckoutInformationPage,
    CheckoutOverviewPage,
    InventoryPage,
)

pytestmark = pytest.mark.ui

PRODUCT_NAMES = ("Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie")
CUSTOMER = Customer(first_name="Jane", last_name="Doe", postal_code="1011 AB")
SINGLE_UNIT = "1"
ORDER_CONFIRMATION = "Thank you for your order!"


def test_checkout_total_includes_tax(
    ui_actor: UiActor,
    inventory_page: InventoryPage,
    cart_page: CartPage,
    checkout_information_page: CheckoutInformationPage,
    checkout_overview_page: CheckoutOverviewPage,
    checkout_complete_page: CheckoutCompletePage,
) -> None:
    ui_actor.log_in()
    chosen_products = [inventory_page.item(name).product() for name in PRODUCT_NAMES]

    for name in PRODUCT_NAMES:
        inventory_page.add_to_cart(name)
    expect(inventory_page.header.cart_badge).to_have_text(str(len(PRODUCT_NAMES)))

    inventory_page.header.open_cart()
    assert cart_page.cart_list.products() == chosen_products
    expect(cart_page.cart_list.item_quantities).to_have_text([SINGLE_UNIT] * len(PRODUCT_NAMES))

    cart_page.check_out()
    checkout_information_page.submit(CUSTOMER)
    assert checkout_overview_page.cart_list.products() == chosen_products
    assert checkout_overview_page.order_summary() == OrderSummary.for_prices(
        product.price for product in chosen_products
    )

    checkout_overview_page.finish()
    expect(checkout_complete_page.confirmation_header).to_have_text(ORDER_CONFIRMATION)
    expect(checkout_complete_page.header.cart_badge).to_be_hidden()
