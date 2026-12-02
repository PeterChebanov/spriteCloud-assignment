import pytest
from playwright.sync_api import expect

from framework.business import UiActor
from framework.ui.pages import InventoryPage, SortOrder

pytestmark = pytest.mark.ui

NAME_Z_TO_A_LABEL = "Name (Z to A)"


def test_products_are_sorted_by_name_from_z_to_a(
    ui_actor: UiActor, inventory_page: InventoryPage
) -> None:
    ui_actor.log_in()
    names_before = inventory_page.product_names.all_inner_texts()

    inventory_page.sort_by(SortOrder.NAME_DESC)

    expect(inventory_page.active_sort_option).to_have_text(NAME_Z_TO_A_LABEL)
    expect(inventory_page.product_names).to_have_text(sorted(names_before, reverse=True))
