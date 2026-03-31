"""Page Object for https://www.saucedemo.com (login page)."""
from __future__ import annotations

from playwright.sync_api import Page, expect

from pages.base_page import BasePage
from utils.constants import BASE_URL


class LoginPage(BasePage):
    """Encapsulates all interactions with the Sauce Demo login page."""

    URL = BASE_URL

    # ── Locators ───────────────────────────────────────────────────────────────
    # Using data-test attributes where available – most resilient to style churn.

    _USERNAME_INPUT = "[data-test='username']"
    _PASSWORD_INPUT = "[data-test='password']"
    _LOGIN_BUTTON = "[data-test='login-button']"
    _ERROR_CONTAINER = "[data-test='error']"

    # ── Navigation ─────────────────────────────────────────────────────────────

    def open(self) -> "LoginPage":
        self.goto(self.URL)
        expect(self.page.locator(self._LOGIN_BUTTON)).to_be_visible()
        return self

    # ── Actions ────────────────────────────────────────────────────────────────

    def enter_username(self, username: str) -> "LoginPage":
        self.page.locator(self._USERNAME_INPUT).fill(username)
        return self

    def enter_password(self, password: str) -> "LoginPage":
        self.page.locator(self._PASSWORD_INPUT).fill(password)
        return self

    def click_login(self) -> "LoginPage":
        self.page.locator(self._LOGIN_BUTTON).click()
        return self

    def login(self, username: str, password: str) -> "LoginPage":
        """Full login sequence in one call."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
        return self

    # ── Assertions / queries ───────────────────────────────────────────────────

    def error_message(self) -> str:
        """Return the visible error text (raises if not present)."""
        locator = self.page.locator(self._ERROR_CONTAINER)
        expect(locator).to_be_visible()
        return locator.inner_text()

    def is_error_visible(self) -> bool:
        return self.page.locator(self._ERROR_CONTAINER).is_visible()

    def assert_error_contains(self, expected: str) -> None:
        expect(self.page.locator(self._ERROR_CONTAINER)).to_contain_text(expected)
