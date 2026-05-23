import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_valid_login(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("tomsmith", "SuperSecretPassword!")
    expect(login_page.get_flash_message()).to_contain_text("You logged into a secure area!")


def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("wronguser", "wrongpass")
    expect(login_page.get_flash_message()).to_contain_text("Your username is invalid!")


def test_logout(page: Page):
    login_page = LoginPage(page)
    login_page.navigate()
    login_page.login("tomsmith", "SuperSecretPassword!")
    page.get_by_role("link", name="Logout").click()
    expect(login_page.get_flash_message()).to_contain_text("You logged out of the secure area!")


def test_multiple_invalid_logins(page: Page):
    login_page = LoginPage(page)

    users = [
        {"username": "wrong1", "password": "wrong"},
        {"username": "wrong2", "password": "bad"},
        {"username": "wrong3", "password": "123"}
    ]

    for user in users:
        login_page.navigate()
        login_page.login(user["username"], user["password"])
        expect(login_page.get_flash_message()).to_contain_text("Your username is invalid!")