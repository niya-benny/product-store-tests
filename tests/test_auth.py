import time

def test_signup_with_new_username(open_homepage):

    page = open_homepage

    # Generate a unique username
    username = f"testuser{int(time.time())}"
    password = "test@123"

    # Click Sign up
    page.get_by_role(
        "link", name="Sign up", exact=True
    ).click()

    # Enter signup details
    page.locator("#sign-username").fill(username)
    page.locator("#sign-password").fill(password)

    # Capture signup alert
    with page.expect_event("dialog") as dialog_info:
        page.locator("#signInModal").get_by_role(
            "button", name="Sign up", exact=True
        ).click()

    dialog = dialog_info.value

    print("Signup Alert:", dialog.message)

    assert dialog.message == "Sign up successful."

    dialog.accept()

def test_login_with_incorrect_password(open_homepage):

    page = open_homepage

    # Click on Log in
    page.get_by_role(
        "link", name="Log in", exact=True
    ).click()

    # Enter username and incorrect password
    page.locator("#loginusername").fill("sreyabenny")
    page.locator("#loginpassword").fill("wrong@123")

    # Capture the browser alert
    with page.expect_event("dialog") as dialog_info:
        page.locator("#logInModal").get_by_role(
            "button", name="Log in", exact=True
        ).click()

    dialog = dialog_info.value

    print("Alert Message:", dialog.message)

    # Verify the wrong-password alert
    assert "Wrong" in dialog.message

    dialog.accept()