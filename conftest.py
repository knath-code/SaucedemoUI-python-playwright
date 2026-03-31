"""
conftest.py – shared fixtures and failure-capture hooks.

Failure artefacts (screenshot + HTML dump) are saved automatically to
reports/artifacts/ whenever a test fails.
"""
from __future__ import annotations

import pytest
from pathlib import Path
from playwright.sync_api import Page

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from utils.constants import (
    BASE_URL,
    VALID_USERNAME,
    VALID_PASSWORD,
    INVENTORY_PATH,
)

ARTIFACT_DIR = Path("reports/artifacts")


# ── Failure artefact capture ───────────────────────────────────────────────────

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page: Page | None = item.funcargs.get("page")
        if page is None:
            return

        ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = item.nodeid.replace("/", "_").replace("::", "__").replace(" ", "_")

        # Screenshot
        screenshot_path = ARTIFACT_DIR / f"{safe_name}.png"
        page.screenshot(path=str(screenshot_path), full_page=True)

        # HTML dump
        html_path = ARTIFACT_DIR / f"{safe_name}.html"
        html_path.write_text(page.content(), encoding="utf-8")

        # Attach to pytest-html report
        if hasattr(report, "extra"):
            from pytest_html import extras as html_extras
            report.extra = getattr(report, "extra", [])
            report.extra.append(html_extras.png(str(screenshot_path)))


# ── Page-object fixtures ───────────────────────────────────────────────────────

@pytest.fixture()
def login_page(page: Page) -> LoginPage:
    lp = LoginPage(page)
    lp.open()
    return lp


@pytest.fixture()
def authenticated_page(page: Page) -> Page:
    """Return a Page that is already logged in and on the inventory page."""
    LoginPage(page).open().login(VALID_USERNAME, VALID_PASSWORD)
    page.wait_for_url(f"**{INVENTORY_PATH}")
    return page


@pytest.fixture()
def inventory_page(authenticated_page: Page) -> InventoryPage:
    ip = InventoryPage(authenticated_page)
    ip.wait_until_loaded()
    return ip


@pytest.fixture()
def cart_page_with_item(authenticated_page: Page):
    """
    Yields (InventoryPage, CartPage, product_name) after adding one item.
    Provides a clean state for cart tests.
    """
    inv = InventoryPage(authenticated_page)
    inv.wait_until_loaded()
    product_name = inv.add_first_product_to_cart()
    cart = CartPage(authenticated_page)
    return inv, cart, product_name
