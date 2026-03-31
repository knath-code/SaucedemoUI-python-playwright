"""
Feature 8 – Login Functionality
Covers every scenario defined in the spec.
"""
import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utils.constants import (
    VALID_USERNAME,
    VALID_PASSWORD,
    LOCKED_USERNAME,
    INVALID_USERNAME,
    INVALID_PASSWORD,
    INVENTORY_PATH,
    ERROR_INVALID_CREDS,
    ERROR_LOCKED_USER,
    ERROR_MISSING_USERNAME,
    ERROR_MISSING_PASSWORD,
)


# ── Scenario: Successful login with valid credentials ──────────────────────────

@pytest.mark.smoke
@pytest.mark.login
def test_successful_login_redirects_to_inventory(login_page: LoginPage):
    """
    Given I am on the login page
    When I enter valid username and password
    And I click the login button
    Then I should be redirected to the inventory page
    """
    login_page.login(VALID_USERNAME, VALID_PASSWORD)

    # Explicit URL assertion – no sleeps
    login_page.wait_for_url_contains(INVENTORY_PATH)

    inv = InventoryPage(login_page.page)
    inv.wait_until_loaded()

    assert INVENTORY_PATH in login_page.current_url, (
        f"Expected URL to contain '{INVENTORY_PATH}', got: {login_page.current_url}"
    )
    assert inv.page_title_text() == "Products"


# ── Scenario: Login with invalid credentials ───────────────────────────────────

@pytest.mark.login
def test_login_invalid_credentials_shows_error(login_page: LoginPage):
    """
    When I enter invalid username and password
    And I click the login button
    Then I should see an error message
    """
    login_page.login(INVALID_USERNAME, INVALID_PASSWORD)
    login_page.assert_error_contains(ERROR_INVALID_CREDS)


# ── Scenario: Login with empty fields ─────────────────────────────────────────

@pytest.mark.login
def test_login_empty_username_shows_validation_error(login_page: LoginPage):
    """
    When I click the login button without entering credentials
    Then I should see a 'Username is required' validation error
    """
    login_page.click_login()
    login_page.assert_error_contains(ERROR_MISSING_USERNAME)


@pytest.mark.login
def test_login_empty_password_shows_validation_error(login_page: LoginPage):
    """
    When I enter a username but leave password empty
    Then I should see a 'Password is required' validation error
    """
    login_page.enter_username(VALID_USERNAME).click_login()
    login_page.assert_error_contains(ERROR_MISSING_PASSWORD)


# ── Scenario: Locked user login attempt ───────────────────────────────────────

@pytest.mark.login
def test_locked_user_login_shows_locked_error(login_page: LoginPage):
    """
    When I login with a locked user account
    Then I should see a locked user error message
    """
    login_page.login(LOCKED_USERNAME, VALID_PASSWORD)
    login_page.assert_error_contains(ERROR_LOCKED_USER)
