class AuthPage:

    def __init__(self, page):
        self.page = page

    def open_signup(self):

    # Wait until the previous modal backdrop is removed
        self.page.locator(".modal-backdrop").wait_for(
        state="detached",
        timeout=10000
    )

        signup_link = self.page.get_by_role(
        "link", name="Sign up", exact=True
    )

        signup_link.click()

        self.page.locator("#signInModal").wait_for(
        state="visible",
        timeout=10000
    )

    def signup(self, username, password):

        modal = self.page.locator("#signInModal")

        modal.wait_for(state="visible", timeout=10000)

        self.page.locator("#sign-username").fill(username)
        self.page.locator("#sign-password").fill(password)

        with self.page.expect_event("dialog") as dialog_info:
            modal.get_by_role(
            "button", name="Sign up", exact=True
        ).click()

        return dialog_info.value

    def open_login(self):
        self.page.get_by_role(
            "link", name="Log in", exact=True
        ).click()

    def login(self, username, password):

        self.page.locator("#loginusername").fill(username)
        self.page.locator("#loginpassword").fill(password)

        self.page.locator("#logInModal").get_by_role(
        "button", name="Log in", exact=True
    ).click()