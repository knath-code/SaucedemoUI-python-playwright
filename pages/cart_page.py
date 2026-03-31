"""Page Object for /cart.html – shopping cart view."""
from __future__ import annotations

from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.constants import BASE_URL, CART_PATH


class CartPage(BasePage):
    """Encapsulates all interactions with the Sauce Demo cart page."""

    URL = BASE_URL + CART_PATH

    # ── Locators ───────────────────────────────────────────────────────────────

    _CART_ITEMS = ".cart_item"
    _ITEM_NAMES = ".inventory_item_name"
    _REMOVE_BUTTONS = "[data-test^='remove']"
    _CONTINUE_SHOPPING = "[data-test='continue-shopping']"
    _CHECKOUT_BUTTON = "[data-test='checkout']"

    # ── Navigation ─────────────────────────────────────────────────────────────

    def open(self) -> "CartPage":
        self.goto(self.URL)
        return self

    def wait_until_loaded(self) -> "CartPage":
        # Cart page always has the checkout button visible (even when empty)
        expect(self.page.locator(self._CHECKOUT_BUTTON)).to_be_visible()
        return self

    # ── Queries ────────────────────────────────────────────────────────────────

    def item_count(self) -> int:
        return self.page.locator(self._CART_ITEMS).count()

    def item_names(self) -> list[str]:
        return self.page.locator(self._ITEM_NAMES).all_inner_texts()

    def is_empty(self) -> bool:
        return self.item_count() == 0

    def contains_product(self, name: str) -> bool:
        return name in self.item_names()

    # ── Actions ────────────────────────────────────────────────────────────────

    def remove_item(self, name: str) -> None:
        """Remove a specific item by matching its slug in data-test."""
        slug = name.lower().replace(" ", "-").replace("(", "").replace(")", "")
        self.page.locator(f"[data-test='remove-{slug}']").click()

    def remove_all_items(self) -> None:
        """Remove every item currently in the cart."""
        for btn in self.page.locator(self._REMOVE_BUTTONS).all():
            btn.click()

    def continue_shopping(self) -> None:
        self.page.locator(self._CONTINUE_SHOPPING).click()
