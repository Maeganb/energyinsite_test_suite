"""
Base Page Object Model
Contains common methods used across all pages
"""
from playwright.sync_api import Page, expect
from typing import Optional
import os


class BasePage:
    """Base class for all Page Objects"""
    
    def __init__(self, page: Page):
        self.page = page
        self.base_url = os.getenv('BASE_URL', 'http://127.0.0.1:8000')
        self.timeout = int(os.getenv('TEST_TIMEOUT', '30000'))
    
    def navigate_to(self, path: str = ""):
        """Navigate to a specific path"""
        if path:
            # Ensure path starts with /
            if not path.startswith('/'):
                path = '/' + path
            url = f"{self.base_url}{path}"
        else:
            url = self.base_url
        
        self.page.goto(url, wait_until='domcontentloaded')
    
    def get_title(self) -> str:
        """Get page title"""
        return self.page.title()
    
    def get_url(self) -> str:
        """Get current URL"""
        return self.page.url
    
    def wait_for_url(self, url_pattern: str, timeout: Optional[int] = None):
        """Wait for URL to match pattern"""
        self.page.wait_for_url(url_pattern, timeout=timeout or self.timeout)
    
    def wait_for_selector(self, selector: str, timeout: Optional[int] = None):
        """Wait for element to be visible"""
        self.page.wait_for_selector(selector, timeout=timeout or self.timeout)
    
    def click(self, selector: str):
        """Click an element"""
        self.page.click(selector)
    
    def fill(self, selector: str, value: str):
        """Fill an input field"""
        self.page.fill(selector, value)
    
    def get_text(self, selector: str) -> str:
        """Get text content of an element"""
        return self.page.locator(selector).text_content()
    
    def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return self.page.locator(selector).is_visible()
    
    def is_hidden(self, selector: str) -> bool:
        """Check if element is hidden"""
        return self.page.locator(selector).is_hidden()
    
    def get_attribute(self, selector: str, attribute: str) -> Optional[str]:
        """Get attribute value of an element"""
        return self.page.locator(selector).get_attribute(attribute)
    
    def screenshot(self, filename: str):
        """Take a screenshot"""
        self.page.screenshot(path=filename)
    
    def wait_for_load_state(self, state: str = 'networkidle'):
        """Wait for page load state"""
        self.page.wait_for_load_state(state)
    
    # Assertions
    def assert_title(self, expected_title: str):
        """Assert page title"""
        expect(self.page).to_have_title(expected_title)
    
    def assert_url_contains(self, text: str):
        """Assert URL contains text"""
        import re
        actual_url = self.page.url
        assert re.search(text, actual_url), f"URL '{actual_url}' does not contain '{text}'"
    
    def assert_element_visible(self, selector: str):
        """Assert element is visible"""
        expect(self.page.locator(selector)).to_be_visible()
    
    def assert_element_hidden(self, selector: str):
        """Assert element is hidden"""
        expect(self.page.locator(selector)).to_be_hidden()
    
    def assert_text_contains(self, selector: str, text: str):
        """Assert element contains text"""
        expect(self.page.locator(selector)).to_contain_text(text)
    
    def assert_element_count(self, selector: str, count: int):
        """Assert number of elements matching selector"""
        expect(self.page.locator(selector)).to_have_count(count)