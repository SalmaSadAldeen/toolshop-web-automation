import json
import os
from pathlib import Path
import pytest


DATA_PATH = Path("data/users.json")


def load_users_data() -> dict:
    with DATA_PATH.open(encoding="utf-8") as file:
        return json.load(file)


USERS_DATA = load_users_data()


@pytest.mark.smoke
@pytest.mark.p1
def test_valid_login(login_page):
    valid_user = USERS_DATA["valid_user"]
    password = os.getenv(
        valid_user["password_env"],
        valid_user["fallback_password"],
    )

    login_page.open()
    login_page.login(valid_user["email"], password)

    assert "/account" in login_page.driver.current_url


@pytest.mark.regression
@pytest.mark.p2
@pytest.mark.parametrize(
    "case",
    USERS_DATA["invalid_cases"],
    ids=[case["id"] for case in USERS_DATA["invalid_cases"]],
)
def test_invalid_login(login_page, case):
    login_page.open()
    login_page.login(case["email"], case["password"])

    error_text = login_page.get_error_message()
    assert case["expected_error"].lower() in error_text.lower()
