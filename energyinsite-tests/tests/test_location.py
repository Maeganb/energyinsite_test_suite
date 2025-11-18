"""
Location Page Tests
"""
import pytest
from pages.location_page import LocationPage


@pytest.mark.regression
@pytest.mark.auth
class TestLocation:
    """Test cases for location analysis functionality"""
    
    def test_location_page_loads(self, authenticated_page, base_url):
        """Test that location page loads correctly"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Verify page loaded
        location.assert_location_page_loaded()
        assert location.is_on_location_page()
    
    @pytest.mark.critical
    def test_map_loads_with_markers(self, authenticated_page, base_url):
        """Test that map loads with project markers"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for map to load
        location.wait_for_map_to_load()
        
        # Verify map has markers
        location.assert_map_has_markers()
        marker_count = location.get_marker_count()
        assert marker_count >= 8  # Should have 8 sample locations
    
    def test_location_table_displays_data(self, authenticated_page, base_url):
        """Test that location table displays data"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for page to load
        authenticated_page.wait_for_timeout(2000)
        
        # Verify table has data
        location.assert_table_has_data()
        row_count = location.get_table_row_count()
        assert row_count >= 8  # Should match number of locations
    
    def test_location_table_data_structure(self, authenticated_page, base_url):
        """Test that location table data has correct structure"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for table to populate
        authenticated_page.wait_for_timeout(2000)
        
        # Get table data
        table_data = location.get_table_data()
        assert len(table_data) > 0
        
        # Verify first row has all required fields
        first_row = table_data[0]
        assert 'site_id' in first_row
        assert 'location' in first_row
        assert 'type' in first_row
        assert 'suitability' in first_row
        assert 'capacity' in first_row
        assert 'status' in first_row
    
    @pytest.mark.critical
    def test_map_marker_click_shows_details(self, authenticated_page, base_url):
        """Test clicking map marker shows site details"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for map to load
        location.wait_for_map_to_load()
        
        # Click first marker
        location.click_map_marker(0)
        
        # Verify site details are shown
        assert location.is_site_details_showing_site()
        details_text = location.get_site_details_text()
        assert 'Site ID' in details_text
        assert 'Suitability Score' in details_text
    
    @pytest.mark.regression
    def test_suitability_filter_all(self, authenticated_page, base_url):
        """Test suitability filter - All sites"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for map to load
        location.wait_for_map_to_load()
        
        # Select 'all' filter (default)
        location.select_suitability_filter('all')
        
        # Count markers
        authenticated_page.wait_for_timeout(1000)
        marker_count = location.get_marker_count()
        assert marker_count == 8
    
    @pytest.mark.regression
    def test_suitability_filter_high(self, authenticated_page, base_url):
        """Test suitability filter - High suitability only"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for map to load
        location.wait_for_map_to_load()
        
        # Select 'high' filter
        location.select_suitability_filter('high')
        
        # Wait for filter to apply
        authenticated_page.wait_for_timeout(1000)
        
        # Verify fewer markers shown
        marker_count = location.get_marker_count()
        assert marker_count < 8  # Should filter out some sites
        assert marker_count > 0  # But should still have some
    
    @pytest.mark.regression
    def test_project_type_selector(self, authenticated_page, base_url):
        """Test project type selector functionality"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Change project type
        location.select_project_type('wind')
        
        # Verify selection changed
        selected_value = location.get_attribute(location.PROJECT_TYPE_SELECT, 'value')
        assert selected_value == 'wind'
    
    def test_site_count_displayed(self, authenticated_page, base_url):
        """Test that site count is displayed"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for map to load
        location.wait_for_map_to_load()
        
        # Get site count text
        site_count = location.get_site_count_text()
        assert site_count is not None
        assert site_count != '0'
    
    def test_criteria_weights_displayed(self, authenticated_page, base_url):
        """Test that suitability criteria are displayed"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Verify criteria items present
        criteria_count = location.get_criteria_count()
        assert criteria_count >= 5  # Should have at least 5 criteria
    
    @pytest.mark.slow
    def test_multiple_marker_clicks(self, authenticated_page, base_url):
        """Test clicking multiple markers updates details"""
        location = LocationPage(authenticated_page)
        location.navigate()
        
        # Wait for map to load
        location.wait_for_map_to_load()
        
        # Click first marker
        location.click_map_marker(0)
        first_details = location.get_site_details_text()
        
        # Click second marker
        location.click_map_marker(1)
        second_details = location.get_site_details_text()
        
        # Verify details changed
        assert first_details != second_details
        assert 'Site ID' in second_details
