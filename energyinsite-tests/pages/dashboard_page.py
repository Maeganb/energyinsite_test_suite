"""
Dashboard Page Object Model
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Page Object for Dashboard page"""
    
    # Locators
    PAGE_TITLE = 'h1'
    USER_EMAIL = '#userEmail'
    LOGOUT_BUTTON = '#logoutBtn'
    
    # Stat cards
    STAT_CARDS = '.stat-card'
    STAT_VALUE = '.stat-value'
    
    # Quick links
    QUICK_LINKS = '.quick-link'
    FORECAST_LINK = '.quick-link[href="forecast.html"]'
    LOCATION_LINK = '.quick-link[href="location.html"]'
    OPTIMIZATION_LINK = '.quick-link[href="optimization.html"]'
    STRATEGY_LINK = '.quick-link[href="strategy.html"]'
    
    # Activity
    ACTIVITY_ITEMS = '.activity-item'
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def navigate(self):
        """Navigate to dashboard page"""
        self.navigate_to('dashboard.html')
    
    def get_page_title(self) -> str:
        """Get dashboard page title"""
        return self.get_text(self.PAGE_TITLE)
    
    def get_user_email(self) -> str:
        """Get displayed user email"""
        return self.get_text(self.USER_EMAIL)
    
    def logout(self):
        """Click logout button"""
        # Wait for logout button to be visible
        self.wait_for_selector(self.LOGOUT_BUTTON)
        self.click(self.LOGOUT_BUTTON)
        # Give the page time to process logout and redirect
        self.page.wait_for_timeout(500)
        self.wait_for_url('**/login.html', timeout=10000)
    
    def get_stat_card_count(self) -> int:
        """Get number of stat cards"""
        return self.page.locator(self.STAT_CARDS).count()
    
    def get_stat_values(self) -> list:
        """Get all stat values"""
        locators = self.page.locator(self.STAT_VALUE).all()
        return [loc.text_content() for loc in locators]
    
    def navigate_to_forecast(self):
        """Navigate to forecast page"""
        # Wait for element to be visible first
        self.wait_for_selector(self.FORECAST_LINK)
        self.click(self.FORECAST_LINK)
        self.wait_for_url('**/forecast.html', timeout=10000)
    
    def navigate_to_location(self):
        """Navigate to location page"""
        # Wait for element to be visible first
        self.wait_for_selector(self.LOCATION_LINK)
        self.click(self.LOCATION_LINK)
        self.wait_for_url('**/location.html', timeout=10000)
    
    def navigate_to_optimization(self):
        """Navigate to optimization page"""
        # Wait for element to be visible first
        self.wait_for_selector(self.OPTIMIZATION_LINK)
        self.click(self.OPTIMIZATION_LINK)
        self.wait_for_url('**/optimization.html', timeout=10000)
    
    def navigate_to_strategy(self):
        """Navigate to strategy page"""
        # Wait for element to be visible first
        self.wait_for_selector(self.STRATEGY_LINK)
        self.click(self.STRATEGY_LINK)
        self.wait_for_url('**/strategy.html', timeout=10000)
    
    def get_activity_count(self) -> int:
        """Get number of activity items"""
        return self.page.locator(self.ACTIVITY_ITEMS).count()
    
    def get_quick_links_count(self) -> int:
        """Get number of quick links"""
        return self.page.locator(self.QUICK_LINKS).count()
    
    # Validation methods
    def is_on_dashboard(self) -> bool:
        """Verify we're on the dashboard page"""
        return 'dashboard.html' in self.get_url()
    
    def assert_dashboard_loaded(self):
        """Assert dashboard is loaded correctly"""
        self.assert_url_contains('dashboard.html')
        self.assert_element_visible(self.PAGE_TITLE)
        self.assert_element_visible(self.USER_EMAIL)
        self.assert_element_visible(self.LOGOUT_BUTTON)
    
    def assert_stat_cards_present(self, expected_count: int = 4):
        """Assert correct number of stat cards"""
        self.assert_element_count(self.STAT_CARDS, expected_count)
