"""Page Object for /inventory.html – product listing & add-to-cart actions."""
from __future__ import annotations

from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.constants import BASE_URL, INVENTORY_PATH, CART_PATH


class InventoryPage(BasePage):
    """Encapsulates all interactions with the Sauce Demo inventory page."""

    URL = BASE_URL + INVENTORY_PATH

    # ── Locators ───────────────────────────────────────────────────────────────

    _PRODUCT_ITEMS = ".inventory_item"
    _PRODUCT_NAMES = ".inventory_item_name"
    _ADD_TO_CART_BUTTONS = "[data-test^='add-to-cart']"
    _REMOVE_BUTTONS = "[data-test^='remove']"
    _CART_BADGE = ".shopping_cart_badge"
    _CART_ICON = ".shopping_cart_link"
    _PAGE_TITLE = ".title"

    # ── Navigation ─────────────────────────────────────────────────────────────

    def wait_until_loaded(self) -> "InventoryPage":
        """Block until the inventory grid is visible."""
        expect(self.page.locator(self._PRODUCT_ITEMS).first).to_be_visible()
        return self

    def go_to_cart(self) -> None:
        self.page.locator(self._CART_ICON).click()
        self.wait_for_url_contains(CART_PATH)

    # ── Queries ────────────────────────────────────────────────────────────────

    def product_count(self) -> int:
        return self.page.locator(self._PRODUCT_ITEMS).count()

    def product_names(self) -> list[str]:
        return self.page.locator(self._PRODUCT_NAMES).all_inner_texts()

    def cart_item_count(self) -> int:
        badge = self.page.locator(self._CART_BADGE)
        if not badge.is_visible():
            return 0
        return int(badge.inner_text())

    def page_title_text(self) -> str:
        return self.page.locator(self._PAGE_TITLE).inner_text()

    # ── Actions ────────────────────────────────────────────────────────────────

    def add_first_product_to_cart(self) -> str:
        """
        Clicks the first 'Add to cart' button.
        Returns the name of the product that was added.
        """
        first_item = self.page.locator(self._PRODUCT_ITEMS).first
        product_name = first_item.locator(".inventory_item_name").inner_text()
        first_item.locator("[data-test^='add-to-cart']").click()
        return product_name

    def add_product_by_name(self, name: str) -> None:
        """Add a specific product to the cart by its display name."""
        # Build a data-test value like "add-to-cart-sauce-labs-backpack"
        slug = name.lower().replace(" ", "-").replace("(", "").replace(")", "")
        self.page.locator(f"[data-test='add-to-cart-{slug}']").click()

    def remove_first_product_from_cart(self) -> None:
        """Click the first visible 'Remove' button on the inventory page."""
        self.page.locator(self._REMOVE_BUTTONS).first.click()

    def reload(self) -> "InventoryPage":
        self.page.reload()
        return self.wait_until_loaded()
