
import time
from playwright.sync_api import expect
from pages.auth_page import AuthPage


def test_signup_with_new_username(open_homepage):

    page = open_homepage
    auth = AuthPage(page)

    username = f"testuser{time.time_ns()}"
    password = "test@123"

    # Sign up
    auth.open_signup()
    signup_dialog = auth.signup(username, password)

    print("Signup Alert:", signup_dialog.message)

    assert signup_dialog.message == "Sign up successful."
    signup_dialog.accept()

    # Log in using the newly created account
    auth.open_login()
    auth.login(username, password)

    # Verify successful login
    expect(page.locator("#nameofuser")).to_have_text(
        f"Welcome {username}",
        timeout=15000
    )


def test_login_with_incorrect_password(open_homepage):

    page = open_homepage
    auth = AuthPage(page)

    username = f"wrongpasstest{time.time_ns()}"
    password = "test@123"

    # Create a new account
    auth.open_signup()
    signup_dialog = auth.signup(username, password)

    assert signup_dialog.message == "Sign up successful."
    signup_dialog.accept()

    # Attempt login with incorrect password
    auth.open_login()
    with page.expect_event("dialog") as login_info:
        auth.login(username, "wrong@123")

    login_dialog = login_info.value

    print("Login Alert:", login_dialog.message)

    assert login_dialog.message == "Wrong password."
    login_dialog.accept()


def test_signup_with_existing_username(open_homepage):

    page = open_homepage
    auth = AuthPage(page)

    # Create a unique username
    username = f"existinguser{time.time_ns()}"
    password = "test@123"

    # First, register the username
    auth.open_signup()
    signup_dialog = auth.signup(username, password)

    assert signup_dialog.message == "Sign up successful."
    signup_dialog.accept()

    # Try registering with the same username again
    auth.open_signup()

    duplicate_dialog = auth.signup(username, password)

    print("Duplicate Signup Alert:", duplicate_dialog.message)

    assert duplicate_dialog.message == "This user already exist."
    duplicate_dialog.accept()

