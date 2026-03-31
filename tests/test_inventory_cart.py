"""
Feature 9 – Inventory & Cart Management
Covers every scenario defined in the spec.
"""
import pytest
from playwright.sync_api import Page, expect

from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.constants import INVENTORY_PATH, CART_PATH


# ── Scenario: Verify product listing ──────────────────────────────────────────

@pytest.mark.smoke
@pytest.mark.cart
def test_inventory_page_displays_products(inventory_page: InventoryPage):
    """
    Then the inventory page should display list of products
    """
    count = inventory_page.product_count()
    assert count > 0, f"Expected at least 1 product, found {count}"

    names = inventory_page.product_names()
    assert len(names) == count
    # Sanity-check every name is non-empty
    assert all(name.strip() for name in names), "Some product names are blank"


# ── Scenario: Add product to cart ─────────────────────────────────────────────

@pytest.mark.smoke
@pytest.mark.cart
def test_add_product_increases_cart_count(inventory_page: InventoryPage):
    """
    When I add a product to the cart
    Then the cart count should increase
    """
    assert inventory_page.cart_item_count() == 0, "Cart should be empty before test"

    inventory_page.add_first_product_to_cart()

    count = inventory_page.cart_item_count()
    assert count == 1, f"Expected cart badge to show 1, got {count}"


# ── Scenario: Remove product from cart ────────────────────────────────────────

@pytest.mark.cart
def test_remove_product_updates_cart(cart_page_with_item):
    """
    Given a product is added to the cart
    When I remove the product
    Then the cart should be updated
    """
    inv, cart, product_name = cart_page_with_item

    # Navigate to the cart and verify item is present
    inv.go_to_cart()
    cart.wait_until_loaded()

    assert cart.contains_product(product_name), (
        f"'{product_name}' not found in cart before removal"
    )
    assert cart.item_count() == 1

    # Remove from the cart page
    cart.remove_item(product_name)

    assert cart.is_empty(), "Cart should be empty after removal"
    # Badge should vanish
    expect(inv.page.locator(".shopping_cart_badge")).to_be_hidden()


# ── Scenario: Cart persistence on refresh ─────────────────────────────────────

@pytest.mark.cart
def test_cart_persists_after_page_refresh(cart_page_with_item):
    """
    Given I have items in the cart
    When I refresh the page
    Then the cart items should persist
    """
    inv, _cart, product_name = cart_page_with_item

    count_before = inv.cart_item_count()
    assert count_before == 1, "Pre-condition: 1 item must be in cart"

    # Reload the inventory page (session cookie keeps cart state)
    inv.reload()

    count_after = inv.cart_item_count()
    assert count_after == count_before, (
        f"Cart count changed after refresh: was {count_before}, now {count_after}"
    )


# ── Smoke: Full happy-path – login → add item → verify cart ───────────────────

@pytest.mark.smoke
@pytest.mark.cart
def test_happy_path_login_add_to_cart_and_verify(page: Page):
    """
    End-to-end smoke: login → land on inventory → add item → open cart → confirm.
    This is the single primary user journey smoke test.
    """
    from pages.login_page import LoginPage
    from utils.constants import VALID_USERNAME, VALID_PASSWORD

    # 1. Login
    lp = LoginPage(page)
    lp.open().login(VALID_USERNAME, VALID_PASSWORD)
    lp.wait_for_url_contains(INVENTORY_PATH)

    # 2. Verify inventory page loads
    inv = InventoryPage(page)
    inv.wait_until_loaded()
    assert inv.product_count() > 0

    # 3. Add the first product to the cart
    product_name = inv.add_first_product_to_cart()
    assert inv.cart_item_count() == 1

    # 4. Open cart and verify item is present
    inv.go_to_cart()
    cart = CartPage(page)
    cart.wait_until_loaded()

    assert not cart.is_empty(), "Cart should not be empty after adding a product"
    assert cart.contains_product(product_name), (
        f"Expected '{product_name}' in cart, found: {cart.item_names()}"
    )
