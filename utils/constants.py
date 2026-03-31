"""
Centralised test constants for Sauce Demo.
Keep credentials here so every test references a single source of truth.
"""

BASE_URL = "https://www.saucedemo.com"

# ── Credentials ────────────────────────────────────────────────────────────────
VALID_USERNAME = "standard_user"
VALID_PASSWORD = "secret_sauce"
LOCKED_USERNAME = "locked_out_user"
INVALID_USERNAME = "bad_user"
INVALID_PASSWORD = "wrong_pass"

# ── Expected copy ──────────────────────────────────────────────────────────────
ERROR_INVALID_CREDS = "Epic sadface: Username and password do not match any user in this service"
ERROR_LOCKED_USER = "Epic sadface: Sorry, this user has been locked out."
ERROR_MISSING_USERNAME = "Epic sadface: Username is required"
ERROR_MISSING_PASSWORD = "Epic sadface: Password is required"

# ── Routes ─────────────────────────────────────────────────────────────────────
INVENTORY_PATH = "/inventory.html"
CART_PATH = "/cart.html"
