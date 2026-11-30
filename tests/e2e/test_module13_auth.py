import os
from uuid import uuid4

import pytest
from playwright.sync_api import sync_playwright, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context()
        yield context.new_page()
        context.close()
        browser.close()


def register_user(page):
    unique = uuid4().hex[:10]
    email = f"{unique}@example.com"

    page.goto(f"{BASE_URL}/register")
    page.fill("#username", f"user_{unique}")
    page.fill("#email", email)
    page.fill("#password", "SecurePass123!")
    page.fill("#confirm_password", "SecurePass123!")

    with page.expect_response(
        lambda r: r.url.endswith("/register")
        and r.request.method == "POST"
    ) as response:
        page.click("#registerButton")

    assert response.value.status == 201
    expect(page.locator("#successMessage")).to_contain_text(
        "Registration successful"
    )
    return email


def test_successful_registration(page):
    register_user(page)


def test_successful_login_and_authenticated_dashboard(page):
    email = register_user(page)
    page.goto(f"{BASE_URL}/login")
    page.fill("#email", email)
    page.fill("#password", "SecurePass123!")

    with page.expect_response(
        lambda r: r.url.endswith("/login")
        and r.request.method == "POST"
    ) as response:
        page.click("#loginButton")

    assert response.value.status == 200

    expect(page.locator("#successMessage")).to_contain_text(
        "Login successful"
    )

    token = page.evaluate(
        "sessionStorage.getItem('access_token')"
    )
    assert token

    expect(page).to_have_url(f"{BASE_URL}/dashboard")
    expect(page.locator("#authStatus")).to_have_text(
        "You are authenticated."
    )
    expect(page.locator("#dashboardContent")).to_be_visible()


def test_short_password_registration(page):
    page.goto(f"{BASE_URL}/register")
    page.fill("#username", "shortpassworduser")
    page.fill("#email", "short@example.com")
    page.fill("#password", "123")
    page.fill("#confirm_password", "123")
    page.click("#registerButton")

    expect(page.locator("#errorAlert")).to_be_visible()
    expect(page.locator("#errorMessage")).to_contain_text(
        "at least 8 characters"
    )


def test_incorrect_password_login(page):
    email = register_user(page)
    page.goto(f"{BASE_URL}/login")
    page.fill("#email", email)
    page.fill("#password", "WrongPassword123!")

    with page.expect_response(
        lambda r: r.url.endswith("/login")
        and r.request.method == "POST"
    ) as response:
        page.click("#loginButton")

    assert response.value.status == 401
    expect(page.locator("#errorAlert")).to_be_visible()
    expect(page.locator("#errorMessage")).to_contain_text(
        "Invalid email or password"
    )
    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    ) is None


def test_dashboard_requires_authentication(page):
    page.goto(f"{BASE_URL}/dashboard")
    expect(page).to_have_url(f"{BASE_URL}/login")


def login_user(page):
    email = register_user(page)

    page.goto(f"{BASE_URL}/login")
    page.fill("#email", email)
    page.fill("#password", "SecurePass123!")
    page.click("#loginButton")

    expect(page).to_have_url(f"{BASE_URL}/dashboard")
    expect(page.locator("#authStatus")).to_have_text(
        "You are authenticated."
    )


def test_authenticated_calculation_persistence(page):
    login_user(page)

    expect(page.locator("#calculationCount")).to_have_text(
        "Saved calculations: 0"
    )

    page.get_by_role("link", name="Open Calculator").click()

    page.fill("#a", "20")
    page.fill("#b", "30")

    with page.expect_response(
        lambda r: r.url.endswith("/calculations")
        and r.request.method == "POST"
    ) as response:
        page.click("#add")

    assert response.value.status == 201

    expect(page.locator("#result")).to_have_text(
        "Result: 50"
    )

    page.goto(f"{BASE_URL}/dashboard")

    expect(page.locator("#calculationCount")).to_have_text(
        "Saved calculations: 1"
    )


def test_logout_and_protected_dashboard(page):
    login_user(page)

    page.click("#logoutButton")

    expect(page).to_have_url(f"{BASE_URL}/login")

    assert page.evaluate(
        "sessionStorage.getItem('access_token')"
    ) is None

    page.goto(f"{BASE_URL}/dashboard")

    expect(page).to_have_url(f"{BASE_URL}/login")
