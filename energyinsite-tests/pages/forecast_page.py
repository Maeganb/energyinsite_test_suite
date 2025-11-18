"""
Forecast Page Object Model
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class ForecastPage(BasePage):
    """Page Object for Forecast page"""
    
    # Locators
    PAGE_TITLE = 'h1'
    
    # Controls
    TIME_RANGE_SELECT = '#timeRange'
    SCENARIO_SELECT = '#scenario'
    REFRESH_BUTTON = '#refreshForecast'
    
    # Charts
    DEMAND_CHART = '#demandChart'
    PRICING_CHART = '#pricingChart'
    SOURCE_CHART = '#sourceChart'
    CHART_CONTAINERS = '.chart-container'
    
    # Data table
    FORECAST_TABLE = '#forecastTableBody'
    TABLE_ROWS = '#forecastTableBody tr'
    
    # Insights
    INSIGHT_CARDS = '.insight-card'
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def navigate(self):
        """Navigate to forecast page"""
        self.navigate_to('forecast.html')
    
    def select_time_range(self, value: str):
        """
        Select time range from dropdown
        
        Args:
            value: Time range value (6m, 1y, 2y, 5y)
        """
        self.page.select_option(self.TIME_RANGE_SELECT, value)
    
    def select_scenario(self, value: str):
        """
        Select scenario from dropdown
        
        Args:
            value: Scenario value (baseline, optimistic, conservative, policy)
        """
        self.page.select_option(self.SCENARIO_SELECT, value)
    
    def click_refresh(self):
        """Click refresh forecast button"""
        self.click(self.REFRESH_BUTTON)
    
    def wait_for_charts_to_load(self):
        """Wait for all charts to render"""
        self.wait_for_selector(self.DEMAND_CHART)
        self.wait_for_selector(self.PRICING_CHART)
        self.wait_for_selector(self.SOURCE_CHART)
        # Additional wait for chart.js to render
        self.page.wait_for_timeout(1000)
    
    def get_chart_count(self) -> int:
        """Get number of chart containers"""
        return self.page.locator(self.CHART_CONTAINERS).count()
    
    def is_demand_chart_visible(self) -> bool:
        """Check if demand chart is visible"""
        return self.is_visible(self.DEMAND_CHART)
    
    def is_pricing_chart_visible(self) -> bool:
        """Check if pricing chart is visible"""
        return self.is_visible(self.PRICING_CHART)
    
    def is_source_chart_visible(self) -> bool:
        """Check if source chart is visible"""
        return self.is_visible(self.SOURCE_CHART)
    
    def get_table_row_count(self) -> int:
        """Get number of rows in forecast table"""
        return self.page.locator(self.TABLE_ROWS).count()
    
    def get_table_data(self) -> list:
        """Get all table data as list of dicts"""
        rows = self.page.locator(self.TABLE_ROWS).all()
        data = []
        for row in rows:
            cells = row.locator('td').all()
            if len(cells) >= 5:
                data.append({
                    'period': cells[0].text_content(),
                    'demand': cells[1].text_content(),
                    'price': cells[2].text_content(),
                    'renewable': cells[3].text_content(),
                    'confidence': cells[4].text_content()
                })
        return data
    
    def get_insight_count(self) -> int:
        """Get number of insight cards"""
        return self.page.locator(self.INSIGHT_CARDS).count()
    
    def take_chart_screenshot(self, chart_selector: str, filename: str):
        """Take screenshot of specific chart"""
        self.page.locator(chart_selector).screenshot(path=filename)
    
    # Validation methods
    def is_on_forecast_page(self) -> bool:
        """Verify we're on the forecast page"""
        return 'forecast.html' in self.get_url()
    
    def assert_forecast_page_loaded(self):
        """Assert forecast page is loaded correctly"""
        self.assert_url_contains('forecast.html')
        self.assert_element_visible(self.TIME_RANGE_SELECT)
        self.assert_element_visible(self.SCENARIO_SELECT)
        self.assert_element_visible(self.REFRESH_BUTTON)
    
    def assert_all_charts_visible(self):
        """Assert all three charts are visible"""
        self.assert_element_visible(self.DEMAND_CHART)
        self.assert_element_visible(self.PRICING_CHART)
        self.assert_element_visible(self.SOURCE_CHART)
    
    def assert_table_has_data(self):
        """Assert forecast table has data"""
        assert self.get_table_row_count() > 0, "Forecast table should have data"
