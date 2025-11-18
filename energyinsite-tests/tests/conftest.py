"""
Pytest configuration and fixtures for EnergyInsite tests
"""
import os
import pytest
from playwright.sync_api import Page, Browser, BrowserContext
from dotenv import load_dotenv
from pathlib import Path
from typing import Generator

# Load environment variables
load_dotenv()

# Configuration
BASE_URL = os.getenv('BASE_URL', 'http://localhost:8000')
TEST_EMAIL = os.getenv('TEST_EMAIL', 'test@energyinsite.com')
TEST_PASSWORD = os.getenv('TEST_PASSWORD', 'password123')


@pytest.fixture(scope="session")
def base_url():
    """Base URL for the application"""
    return BASE_URL


@pytest.fixture(scope="session")
def test_credentials():
    """Test user credentials"""
    return {
        'email': TEST_EMAIL,
        'password': TEST_PASSWORD
    }


@pytest.fixture(scope="function")
def page(browser: Browser) -> Generator[Page, None, None]:
    """Create a new page for each test"""
    context = browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        locale='en-US',
        timezone_id='America/New_York',
    )
    # Browser launched in headless mode via pytest-playwright config
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(scope="function")
def authenticated_page(browser: Browser, base_url: str, test_credentials: dict) -> Generator[Page, None, None]:
    """
    Create a page with authenticated session
    Performs fresh login for each test
    """
    context = browser.new_context(
        viewport={'width': 1920, 'height': 1080}
    )
    # Browser launched in headless mode via pytest-playwright config
    page = context.new_page()
    
    # Perform login
    try:
        # Navigate to login page
        page.goto(f"{base_url}/login.html", wait_until='domcontentloaded', timeout=15000)
        
        # Wait for form to be ready
        page.wait_for_selector('input[name="email"]', state='visible', timeout=10000)
        page.wait_for_selector('input[name="password"]', state='visible', timeout=10000)
        page.wait_for_selector('button[type="submit"]', state='visible', timeout=10000)
        
        # Fill credentials
        page.fill('input[name="email"]', test_credentials['email'])
        page.fill('input[name="password"]', test_credentials['password'])
        
        # Click submit button
        page.click('button[type="submit"]')
        
        # Wait for redirect to dashboard with increased timeout
        page.wait_for_url('**/dashboard.html', timeout=15000)
        
        # Wait for dashboard to be fully loaded
        page.wait_for_selector('h1', state='visible', timeout=10000)
        page.wait_for_selector('#userEmail', state='visible', timeout=10000)
        
    except Exception as e:
        print(f"\n⚠️  Authentication failed: {e}")
        print(f"Current URL: {page.url}")
        page.screenshot(path='reports/screenshots/auth_failure.png')
        raise
    
    yield page
    context.close()


@pytest.fixture(scope="function")
def public_page(browser: Browser) -> Generator[Page, None, None]:
    """
    Create a page without authentication for testing public pages
    """
    context = browser.new_context(
        viewport={'width': 1920, 'height': 1080}
    )
    # Browser launched in headless mode via pytest-playwright config
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture(autouse=True)
def screenshot_on_failure(request, page: Page):
    """
    Automatically take screenshot on test failure
    """
    yield
    
    # Check if test failed
    if hasattr(request.node, 'rep_call') and hasattr(request.node.rep_call, 'failed') and request.node.rep_call.failed:
        screenshot_dir = Path('reports/screenshots')
        screenshot_dir.mkdir(parents=True, exist_ok=True)
        
        screenshot_path = screenshot_dir / f"{request.node.name}.png"
        try:
            page.screenshot(path=str(screenshot_path))
            print(f"\n📸 Screenshot saved: {screenshot_path}")
        except Exception as e:
            print(f"\n⚠️  Could not capture screenshot: {e}")


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test result for screenshot fixture
    """
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)


# Pytest markers
def pytest_configure(config):
    """Register custom markers"""
    config.addinivalue_line("markers", "smoke: Quick smoke tests")
    config.addinivalue_line("markers", "regression: Full regression tests")
    config.addinivalue_line("markers", "visual: Visual regression tests")
    config.addinivalue_line("markers", "slow: Slow-running tests")
    config.addinivalue_line("markers", "auth: Tests requiring authentication")
    config.addinivalue_line("markers", "public: Tests for public pages")
    config.addinivalue_line("markers", "critical: Critical path tests")
