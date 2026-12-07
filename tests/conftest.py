import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="session")
def user_data():
    return {
        "name": "Anastasiia",
        "role": "QA",
        "age": 26
    }

@pytest.fixture
def admin_user():
    return {
        "name": "Admin",
        "role": "administrator"
    }


@pytest.fixture
def admin_permissions(admin_user):
    return {
        "user": admin_user,
        "permissions": ["read", "write", "delete"]
    }

@pytest.fixture
def test_resource():
    print("Setting up resource")

    yield

    print("Cleaning up resource")

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        yield page

        browser.close()