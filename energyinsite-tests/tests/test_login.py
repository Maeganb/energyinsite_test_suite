"""
Login Page Tests
"""
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@pytest.mark.smoke
@pytest.mark.auth
@pytest.mark.critical
class TestLogin:
    """Test cases for login functionality"""
    
    def test_login_page_loads(self, public_page, base_url):
        """Test that login page loads correctly"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Verify page loaded
        login_page.assert_login_page_loaded()
        assert login_page.is_on_login_page()
        
        # Verify title
        assert "Login" in login_page.get_title()
    
    def test_successful_login(self, public_page, base_url, test_credentials):
        """Test successful login with valid credentials"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Perform login
        login_page.login_and_wait(
            test_credentials['email'],
            test_credentials['password']
        )
        
        # Verify redirect to dashboard
        dashboard = DashboardPage(public_page)
        assert dashboard.is_on_dashboard()
        dashboard.assert_dashboard_loaded()
    
    def test_login_with_invalid_email(self, public_page, base_url):
        """Test login with invalid email"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Try to login with wrong email
        login_page.login(
            'wrong@email.com',
            'password123'
        )
        
        # Verify error message appears
        public_page.wait_for_timeout(1000)  # Wait for error to display
        assert login_page.is_error_displayed()
        error_msg = login_page.get_error_message()
        assert 'Invalid' in error_msg or 'credentials' in error_msg.lower()
    
    def test_login_with_invalid_password(self, public_page, base_url, test_credentials):
        """Test login with invalid password"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Try to login with wrong password
        login_page.login(
            test_credentials['email'],
            'wrongpassword'
        )
        
        # Verify error message appears
        public_page.wait_for_timeout(1000)
        assert login_page.is_error_displayed()
    
    def test_login_with_empty_credentials(self, public_page, base_url):
        """Test login with empty credentials"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Try to submit empty form
        login_page.click(login_page.SUBMIT_BUTTON)
        
        # Verify still on login page (HTML5 validation prevents submission)
        assert login_page.is_on_login_page()
    
    @pytest.mark.regression
    def test_remember_me_checkbox(self, public_page, base_url, test_credentials):
        """Test remember me checkbox functionality"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Verify checkbox is not checked by default
        assert not login_page.is_remember_me_checked()
        
        # Check the checkbox
        login_page.click(login_page.REMEMBER_ME_CHECKBOX)
        assert login_page.is_remember_me_checked()
    
    @pytest.mark.regression
    def test_login_ui_elements(self, public_page, base_url):
        """Test all UI elements are present on login page"""
        login_page = LoginPage(public_page)
        login_page.navigate()
        
        # Verify all elements present
        login_page.assert_element_visible(login_page.EMAIL_INPUT)
        login_page.assert_element_visible(login_page.PASSWORD_INPUT)
        login_page.assert_element_visible(login_page.SUBMIT_BUTTON)
        login_page.assert_element_visible(login_page.REMEMBER_ME_CHECKBOX)
        login_page.assert_element_visible(login_page.FORGOT_PASSWORD_LINK)
        login_page.assert_element_visible(login_page.LOGIN_HELP)
