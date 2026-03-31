"""Base Page Object – every page inherits from this."""
from __future__ import annotations

import os
from pathlib import Path

from playwright.sync_api import Page, expect


SCREENSHOT_DIR = Path("reports/artifacts")


class BasePage:
    """Shared helpers used by all page objects."""

    def __init__(self, page: Page) -> None:
        self.page = page

    # ── Navigation helpers ─────────────────────────────────────────────────────

    def goto(self, url: str) -> None:
        self.page.goto(url)

    @property
    def title(self) -> str:
        return self.page.title()

    @property
    def current_url(self) -> str:
        return self.page.url

    # ── Visibility / wait helpers ──────────────────────────────────────────────

    def wait_for_url_contains(self, path: str, timeout: int = 10_000) -> None:
        self.page.wait_for_url(f"**{path}", timeout=timeout)

    # ── Screenshot on failure ──────────────────────────────────────────────────

    def capture_screenshot(self, name: str) -> Path:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        path = SCREENSHOT_DIR / f"{name}.png"
        self.page.screenshot(path=str(path), full_page=True)
        return path

    def capture_html_dump(self, name: str) -> Path:
        SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
        path = SCREENSHOT_DIR / f"{name}.html"
        path.write_text(self.page.content(), encoding="utf-8")
        return path