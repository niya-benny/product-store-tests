class AuthPage:

    def __init__(self, page):
        self.page = page

    def open_signup(self):
        self.page.get_by_role(
            "link", name="Sign up", exact=True
        ).click()

    def signup(self, username, password):
        self.page.locator("#sign-username").fill(username)
        self.page.locator("#sign-password").fill(password)

        with self.page.expect_event("dialog") as dialog_info:
            self.page.locator("#signInModal").get_by_role(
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