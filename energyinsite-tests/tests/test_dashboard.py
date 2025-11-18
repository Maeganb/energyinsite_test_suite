"""
Dashboard Page Tests
"""
import pytest
from pages.dashboard_page import DashboardPage


@pytest.mark.smoke
@pytest.mark.auth
class TestDashboard:
    """Test cases for dashboard functionality"""
    
    def test_dashboard_loads_after_login(self, authenticated_page, base_url, test_credentials):
        """Test that dashboard loads correctly after login"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Verify dashboard loaded
        dashboard.assert_dashboard_loaded()
        assert dashboard.is_on_dashboard()
        
        # Verify user email is displayed
        user_email = dashboard.get_user_email()
        assert user_email == test_credentials['email']
    
    def test_dashboard_shows_stat_cards(self, authenticated_page, base_url):
        """Test that dashboard displays stat cards"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Verify stat cards are present
        dashboard.assert_stat_cards_present(4)
        
        # Verify stat values are displayed
        stat_values = dashboard.get_stat_values()
        assert len(stat_values) == 4
        assert all(val for val in stat_values)  # All values should be non-empty
    
    def test_dashboard_shows_quick_links(self, authenticated_page, base_url):
        """Test that dashboard displays quick access links"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Verify quick links are present
        quick_links_count = dashboard.get_quick_links_count()
        assert quick_links_count == 4  # Forecast, Location, Optimize, Strategy
        
        # Verify specific links are visible
        dashboard.assert_element_visible(dashboard.FORECAST_LINK)
        dashboard.assert_element_visible(dashboard.LOCATION_LINK)
        dashboard.assert_element_visible(dashboard.OPTIMIZATION_LINK)
        dashboard.assert_element_visible(dashboard.STRATEGY_LINK)
    
    def test_dashboard_shows_activity(self, authenticated_page, base_url):
        """Test that dashboard displays recent activity"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Verify activity items are present
        activity_count = dashboard.get_activity_count()
        assert activity_count > 0
    
    @pytest.mark.critical
    def test_logout_functionality(self, authenticated_page, base_url):
        """Test logout functionality"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Perform logout
        dashboard.logout()
        
        # Verify redirected to login page
        assert 'login.html' in dashboard.get_url()
    
    @pytest.mark.regression
    def test_navigate_to_forecast(self, authenticated_page, base_url):
        """Test navigation to forecast page from dashboard"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Navigate to forecast
        dashboard.navigate_to_forecast()
        
        # Verify on forecast page
        assert 'forecast.html' in dashboard.get_url()
    
    @pytest.mark.regression
    def test_navigate_to_location(self, authenticated_page, base_url):
        """Test navigation to location page from dashboard"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Navigate to location
        dashboard.navigate_to_location()
        
        # Verify on location page
        assert 'location.html' in dashboard.get_url()
    
    @pytest.mark.regression
    def test_navigate_to_optimization(self, authenticated_page, base_url):
        """Test navigation to optimization page from dashboard"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Navigate to optimization
        dashboard.navigate_to_optimization()
        
        # Verify on optimization page
        assert 'optimization.html' in dashboard.get_url()
    
    @pytest.mark.regression
    def test_navigate_to_strategy(self, authenticated_page, base_url):
        """Test navigation to strategy page from dashboard"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        # Navigate to strategy
        dashboard.navigate_to_strategy()
        
        # Verify on strategy page
        assert 'strategy.html' in dashboard.get_url()
    
    @pytest.mark.regression
    def test_dashboard_page_title(self, authenticated_page, base_url):
        """Test dashboard page title"""
        dashboard = DashboardPage(authenticated_page)
        dashboard.navigate()
        
        page_title = dashboard.get_page_title()
        assert 'Data Center Site Assessment Dashboard' in page_title or 'Dashboard' in page_title
