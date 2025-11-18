# EnergyInsite Test Suite

Automated testing framework for EnergyInsite energy data analytics platform using Playwright and Python.

## Project Structure

```
energyinsite-tests/
├── .github/
│   └── workflows/
│       └── playwright.yml      # GitHub Actions CI/CD
├── tests/
│   ├── conftest.py            # Pytest fixtures and configuration
│   ├── test_login.py          # Login functionality tests
│   ├── test_dashboard.py      # Dashboard tests
│   ├── test_forecast.py       # Forecast page tests
│   └── test_location.py       # Location analysis tests
├── pages/
│   ├── __init__.py
│   ├── base_page.py           # Base Page Object Model
│   ├── login_page.py          # Login page POM
│   ├── dashboard_page.py      # Dashboard page POM
│   ├── forecast_page.py       # Forecast page POM
│   └── location_page.py       # Location page POM
├── reports/                    # Test reports (auto-generated)
├── .env                       # Environment configuration
├── .env.example               # Environment template
├── .gitignore
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Setup

### Prerequisites
- Python 3.8+
- pip
- Mock EnergyInsite app running on http://localhost:8000

### Installation

1. **Clone or download this project**

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Activate on macOS/Linux
   source venv/bin/activate
   
   # Activate on Windows
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install chromium
   ```

5. **Configure environment**
   ```bash
   # Copy .env.example to .env (already done by default)
   # Edit .env if needed to change settings
   ```

## Running Tests

### Run All Tests
```bash
pytest
```

### Run Specific Test File
```bash
pytest tests/test_login.py
pytest tests/test_dashboard.py
pytest tests/test_forecast.py
pytest tests/test_location.py
```

### Run Tests by Marker

**Smoke tests (quick, critical tests):**
```bash
pytest -m smoke
```

**Regression tests (comprehensive):**
```bash
pytest -m regression
```

**Visual tests (screenshot-based):**
```bash
pytest -m visual
```

**Critical path tests:**
```bash
pytest -m critical
```

**Authentication tests:**
```bash
pytest -m auth
```

### Run Tests in Headed Mode (see browser)
```bash
pytest --headed
```

### Run Tests with Specific Browser
```bash
pytest --browser chromium
pytest --browser firefox
pytest --browser webkit
```

### Run Tests in Parallel
```bash
pytest -n 4  # Use 4 workers
pytest -n auto  # Auto-detect CPU count
```

### Generate HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

## Test Categories

Tests are organized by markers:

- **smoke**: Quick smoke tests (run on every commit)
- **regression**: Full regression suite (run on PR)
- **visual**: Visual regression tests
- **slow**: Slow-running tests
- **auth**: Tests requiring authentication
- **public**: Tests for public pages
- **critical**: Critical path tests

## Page Object Model

This framework uses the Page Object Model (POM) pattern:

```python
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

def test_example(authenticated_page):
    # Use page objects for clean, maintainable tests
    dashboard = DashboardPage(authenticated_page)
    dashboard.navigate()
    dashboard.assert_dashboard_loaded()
    dashboard.navigate_to_forecast()
```

## Configuration

### Environment Variables (.env)

```bash
# Application URL
BASE_URL=http://localhost:8000

# Test Credentials
TEST_EMAIL=test@energyinsite.com
TEST_PASSWORD=password123

# Browser Settings
HEADLESS=true
SLOW_MO=0
BROWSER=chromium

# Test Execution
PARALLEL_WORKERS=4
TEST_TIMEOUT=30000
```

### Pytest Configuration (pytest.ini)

- Test discovery patterns
- Markers registration
- Parallel execution settings
- HTML reporting
- Retry on failure settings
- Logging configuration

## Fixtures

### Available Fixtures (tests/conftest.py)

- `base_url`: Application base URL
- `test_credentials`: Test user credentials
- `page`: New browser page for each test
- `authenticated_page`: Pre-authenticated page
- `public_page`: Public page without auth
- `screenshot_on_failure`: Auto-screenshot on test failure

### Example Usage

```python
def test_login(public_page, base_url, test_credentials):
    login_page = LoginPage(public_page)
    login_page.navigate()
    login_page.login(test_credentials['email'], test_credentials['password'])
```

## Writing New Tests

### 1. Create Test File

```python
# tests/test_new_feature.py
import pytest
from pages.your_page import YourPage

@pytest.mark.regression
@pytest.mark.auth
class TestNewFeature:
    
    def test_feature_works(self, authenticated_page):
        page = YourPage(authenticated_page)
        page.navigate()
        # Your test logic here
```

### 2. Create Page Object (if needed)

```python
# pages/your_page.py
from pages.base_page import BasePage

class YourPage(BasePage):
    # Locators
    ELEMENT_SELECTOR = '#your-element'
    
    def __init__(self, page):
        super().__init__(page)
    
    def navigate(self):
        self.navigate_to('your-page.html')
    
    def your_action(self):
        self.click(self.ELEMENT_SELECTOR)
```

## CI/CD

GitHub Actions workflow automatically runs tests on:
- Push to main branch (smoke tests)
- Pull requests (smoke + regression)
- Manual trigger (all tests)

See `.github/workflows/playwright.yml` for configuration.

## Reports

Test reports are generated in the `reports/` directory:

- **HTML Report**: `reports/report.html`
- **Screenshots**: `reports/screenshots/` (on failure)
- **Videos**: `reports/videos/` (on failure)
- **Logs**: `reports/test.log`

## Debugging

### View Browser
```bash
pytest --headed --slowmo 1000
```

### Pause on Failure
```bash
pytest --pdb
```

### Verbose Output
```bash
pytest -v -s
```

### Run Single Test
```bash
pytest tests/test_login.py::TestLogin::test_successful_login -v
```

## Troubleshooting

### Mock App Not Running
Ensure the mock EnergyInsite app is running:
```bash
cd ../mock_app
python server.py
```

### Authentication Issues
Delete auth.json to reset authentication state:
```bash
rm auth.json
```

### Playwright Installation Issues
Reinstall Playwright browsers:
```bash
playwright install --force chromium
```

### Port Conflicts
Change BASE_URL in `.env` if mock app runs on different port.

## Best Practices

1. **Use Page Objects** - Keep tests clean and maintainable
2. **Use Fixtures** - Reuse authentication and setup
3. **Use Markers** - Categorize tests appropriately
4. **Write Assertions** - Use clear, descriptive assertions
5. **Keep Tests Independent** - Each test should run standalone
6. **Use Waits** - Always wait for elements before interacting
7. **Screenshot on Failure** - Already configured automatically

## Migration to Real EnergyInsite

When you get access to real EnergyInsite:

1. **Update .env:**
   ```bash
   BASE_URL=https://real-energyinsite.com
   TEST_EMAIL=your-real-email@company.com
   TEST_PASSWORD=your-real-password
   ```

2. **Update selectors** in page objects if UI differs

3. **Update test data expectations** if real data differs

4. **Add API authentication** if needed

5. **Update fixtures** for real auth flow

## Support

For issues or questions:
1. Check this README
2. Review test examples
3. Check GitHub Issues

## License

Internal testing framework - not for public distribution.
