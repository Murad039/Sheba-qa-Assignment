from playwright.sync_api import Page, expect

class OrangeHRMPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_input = page.get_by_role("textbox", name="Username")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.leave_menu = page.get_by_role("link", name="Leave")
        self.apply_submenu = page.get_by_role("link", name="Apply")
        self.leave_type_dropdown = page.get_by_text("-- Select --")
        self.calendar_icon = page.locator("form i").nth(2)
        self.comment_box = page.locator("textarea")
        self.apply_button = page.get_by_role("button", name="Apply")

    def login(self, username: str, password: str):
        self.page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
        expect(self.username_input).to_be_visible(timeout=600)
        self.username_input.click()
        self.username_input.fill(username)
        self.password_input.click()
        self.password_input.fill(password)
        self.login_button.click()
        expect(self.leave_menu).to_be_visible(timeout=6000)

    def navigate_to_apply_leave(self):
        self.leave_menu.click()
        expect(self.apply_submenu).to_be_visible(timeout=3000)
        self.apply_submenu.click()
        expect(self.leave_type_dropdown).to_be_visible(timeout=6000)

    def apply_leave(self, leave_type: str, day: str, comment: str):
        self.leave_type_dropdown.click()
        self.page.get_by_text(leave_type).click()
        self.calendar_icon.click()
        self.page.get_by_text(day, exact=True).click()
        self.comment_box.click()
        self.comment_box.fill(comment)
        self.apply_button.click()
