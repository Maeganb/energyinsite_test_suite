"""
Location Page Object Model
"""
from playwright.sync_api import Page
from pages.base_page import BasePage


class LocationPage(BasePage):
    """Page Object for Location Analysis page"""
    
    # Locators
    PAGE_TITLE = 'h1'
    
    # Controls
    PROJECT_TYPE_SELECT = '#projectType'
    SUITABILITY_FILTER = '#suitabilityFilter'
    ANALYZE_BUTTON = '#analyzeLocation'
    
    # Map
    MAP_CONTAINER = '#map'
    MAP_MARKERS = '.leaflet-marker-icon'
    SITE_COUNT = '#siteCount'
    
    # Sidebar
    SITE_DETAILS = '#siteDetails'
    CRITERIA_ITEMS = '.criteria-item'
    
    # Table
    LOCATION_TABLE = '#locationTableBody'
    TABLE_ROWS = '#locationTableBody tr'
    
    def __init__(self, page: Page):
        super().__init__(page)
    
    def navigate(self):
        """Navigate to location page"""
        self.navigate_to('location.html')
    
    def wait_for_map_to_load(self):
        """Wait for map to fully load"""
        self.wait_for_selector(self.MAP_CONTAINER)
        # Wait for Leaflet to initialize
        self.page.wait_for_function(
            "document.querySelector('#map .leaflet-container') !== null"
        )
        # Additional wait for markers
        self.page.wait_for_timeout(1000)
    
    def select_project_type(self, value: str):
        """
        Select project type from dropdown
        
        Args:
            value: Project type (solar, wind, battery, hybrid)
        """
        self.page.select_option(self.PROJECT_TYPE_SELECT, value)
    
    def select_suitability_filter(self, value: str):
        """
        Select suitability filter
        
        Args:
            value: Filter value (all, high, medium, low)
        """
        self.page.select_option(self.SUITABILITY_FILTER, value)
    
    def click_analyze_location(self):
        """Click analyze location button"""
        self.click(self.ANALYZE_BUTTON)
    
    def get_marker_count(self) -> int:
        """Get number of markers on map"""
        self.wait_for_map_to_load()
        return self.page.locator(self.MAP_MARKERS).count()
    
    def get_site_count_text(self) -> str:
        """Get displayed site count"""
        return self.get_text(self.SITE_COUNT)
    
    def click_map_marker(self, index: int = 0):
        """
        Click a marker on the map
        
        Args:
            index: Marker index (0-based)
        """
        markers = self.page.locator(self.MAP_MARKERS).all()
        if index < len(markers):
            markers[index].click()
            # Wait for details to load
            self.page.wait_for_timeout(500)
    
    def get_site_details_text(self) -> str:
        """Get site details sidebar text"""
        return self.get_text(self.SITE_DETAILS)
    
    def is_site_details_showing_site(self) -> bool:
        """Check if site details is showing actual site info (not placeholder)"""
        details_text = self.get_site_details_text()
        return 'Site ID' in details_text
    
    def get_table_row_count(self) -> int:
        """Get number of rows in location table"""
        return self.page.locator(self.TABLE_ROWS).count()
    
    def get_table_data(self) -> list:
        """Get all table data as list of dicts"""
        rows = self.page.locator(self.TABLE_ROWS).all()
        data = []
        for row in rows:
            cells = row.locator('td').all()
            if len(cells) >= 6:
                data.append({
                    'site_id': cells[0].text_content(),
                    'location': cells[1].text_content(),
                    'type': cells[2].text_content(),
                    'suitability': cells[3].text_content(),
                    'capacity': cells[4].text_content(),
                    'status': cells[5].text_content()
                })
        return data
    
    def get_criteria_count(self) -> int:
        """Get number of suitability criteria"""
        return self.page.locator(self.CRITERIA_ITEMS).count()
    
    # Validation methods
    def is_on_location_page(self) -> bool:
        """Verify we're on the location page"""
        return 'location.html' in self.get_url()
    
    def assert_location_page_loaded(self):
        """Assert location page is loaded correctly"""
        self.assert_url_contains('location.html')
        self.assert_element_visible(self.PROJECT_TYPE_SELECT)
        self.assert_element_visible(self.SUITABILITY_FILTER)
        self.assert_element_visible(self.MAP_CONTAINER)
    
    def assert_map_has_markers(self):
        """Assert map has at least one marker"""
        assert self.get_marker_count() > 0, "Map should have markers"
    
    def assert_table_has_data(self):
        """Assert location table has data"""
        assert self.get_table_row_count() > 0, "Location table should have data"
