"""
Login Page Object Model
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object for Login page"""
    
    # Locators
    EMAIL_INPUT = 'input[name="email"]'
    PASSWORD_INPUT = 'input[name="password"]'
    SUBMIT_BUTTON = 'button[type="submit"]'
    REMEMBER_ME_CHECKBOX = 'input[name="remember"]'
    FORGOT_PASSWORD_LINK = 'a.forgot-password'
    ERROR_MESSAGE = '#loginError'
    LOGIN_HELP = '.login-help'
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def navigate(self):
        """Navigate to login page"""
        self.navigate_to('login.html')
    
    def login(self, email: str, password: str, remember_me: bool = False):
        """
        Perform login with credentials
        
        Args:
            email: User email
            password: User password
            remember_me: Whether to check remember me checkbox
        """
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        
        if remember_me:
            self.click(self.REMEMBER_ME_CHECKBOX)
        
        self.click(self.SUBMIT_BUTTON)
    
    def login_and_wait(self, email: str, password: str):
        """
        Login and wait for redirect to dashboard
        """
        self.login(email, password)
        self.wait_for_url('**/dashboard.html')
    
    def get_error_message(self) -> str:
        """Get error message text"""
        self.wait_for_selector(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)
    
    def is_error_displayed(self) -> bool:
        """Check if error message is displayed"""
        return self.is_visible(self.ERROR_MESSAGE)
    
    def click_forgot_password(self):
        """Click forgot password link"""
        self.click(self.FORGOT_PASSWORD_LINK)
    
    def is_remember_me_checked(self) -> bool:
        """Check if remember me is checked"""
        return self.page.locator(self.REMEMBER_ME_CHECKBOX).is_checked()
    
    # Validation methods
    def is_on_login_page(self) -> bool:
        """Verify we're on the login page"""
        return 'login.html' in self.get_url()
    
    def assert_login_page_loaded(self):
        """Assert login page is loaded correctly"""
        self.assert_url_contains('login.html')
        self.assert_element_visible(self.EMAIL_INPUT)
        self.assert_element_visible(self.PASSWORD_INPUT)
        self.assert_element_visible(self.SUBMIT_BUTTON)
