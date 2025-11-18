"""
Forecast Page Tests
"""
import pytest
from pages.forecast_page import ForecastPage


@pytest.mark.regression
@pytest.mark.auth
class TestForecast:
    """Test cases for forecast functionality"""
    
    def test_forecast_page_loads(self, authenticated_page, base_url):
        """Test that forecast page loads correctly"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Verify page loaded
        forecast.assert_forecast_page_loaded()
        assert forecast.is_on_forecast_page()
    
    @pytest.mark.visual
    @pytest.mark.critical
    def test_forecast_charts_render(self, authenticated_page, base_url):
        """Test that all forecast charts render correctly"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Wait for charts to load
        forecast.wait_for_charts_to_load()
        
        # Verify all charts are visible
        forecast.assert_all_charts_visible()
        assert forecast.is_demand_chart_visible()
        assert forecast.is_pricing_chart_visible()
        assert forecast.is_source_chart_visible()
        
        # Verify chart count
        chart_count = forecast.get_chart_count()
        assert chart_count >= 3
    
    def test_forecast_table_displays_data(self, authenticated_page, base_url):
        """Test that forecast table displays data"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Wait for page to load
        authenticated_page.wait_for_timeout(2000)
        
        # Verify table has data
        forecast.assert_table_has_data()
        row_count = forecast.get_table_row_count()
        assert row_count >= 12  # Should have at least 12 months
    
    def test_forecast_table_data_structure(self, authenticated_page, base_url):
        """Test that forecast table data has correct structure"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Wait for table to populate
        authenticated_page.wait_for_timeout(2000)
        
        # Get table data
        table_data = forecast.get_table_data()
        assert len(table_data) > 0
        
        # Verify first row has all required fields
        first_row = table_data[0]
        assert 'period' in first_row
        assert 'demand' in first_row
        assert 'price' in first_row
        assert 'renewable' in first_row
        assert 'confidence' in first_row
    
    @pytest.mark.regression
    def test_time_range_selector(self, authenticated_page, base_url):
        """Test time range selector functionality"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Change time range
        forecast.select_time_range('2y')
        
        # Verify selection changed
        selected_value = forecast.get_attribute(forecast.TIME_RANGE_SELECT, 'value')
        assert selected_value == '2y'
    
    @pytest.mark.regression
    def test_scenario_selector(self, authenticated_page, base_url):
        """Test scenario selector functionality"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Change scenario
        forecast.select_scenario('optimistic')
        
        # Verify selection changed
        selected_value = forecast.get_attribute(forecast.SCENARIO_SELECT, 'value')
        assert selected_value == 'optimistic'
    
    @pytest.mark.regression
    def test_refresh_forecast_button(self, authenticated_page, base_url):
        """Test refresh forecast button"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Wait for initial load
        forecast.wait_for_charts_to_load()
        
        # Click refresh button
        forecast.click_refresh()
        
        # Verify page still loaded (no errors)
        assert forecast.is_on_forecast_page()
        forecast.assert_all_charts_visible()
    
    def test_insights_displayed(self, authenticated_page, base_url):
        """Test that insight cards are displayed"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Verify insights present
        insight_count = forecast.get_insight_count()
        assert insight_count >= 3  # Should have at least 3 insights
    
    @pytest.mark.visual
    @pytest.mark.slow
    def test_demand_chart_screenshot(self, authenticated_page, base_url):
        """Test demand chart visual appearance"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        # Wait for chart to load
        forecast.wait_for_charts_to_load()
        
        # Take screenshot
        forecast.take_chart_screenshot(
            forecast.DEMAND_CHART,
            'reports/screenshots/demand_chart.png'
        )
        
        # Verify chart is visible
        assert forecast.is_demand_chart_visible()
    
    @pytest.mark.regression
    def test_multiple_scenario_changes(self, authenticated_page, base_url):
        """Test changing scenarios multiple times"""
        forecast = ForecastPage(authenticated_page)
        forecast.navigate()
        
        scenarios = ['baseline', 'optimistic', 'conservative', 'policy']
        
        for scenario in scenarios:
            forecast.select_scenario(scenario)
            selected = forecast.get_attribute(forecast.SCENARIO_SELECT, 'value')
            assert selected == scenario
