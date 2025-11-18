# EnergyInsite Test Suite

[![Tests](https://github.com/YOUR_USERNAME/energyinsite-test-suite/actions/workflows/nightly-tests.yml/badge.svg)](https://github.com/YOUR_USERNAME/energyinsite-test-suite/actions/workflows/nightly-tests.yml)
[![Python Version](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/downloads/)
[![Playwright](https://img.shields.io/badge/playwright-1.40%2B-green)](https://playwright.dev/)

Automated end-to-end testing suite for the EnergyInsite web application using Playwright and Python.

## 📋 Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Running Tests](#running-tests)
- [Test Reports](#test-reports)
- [CI/CD Integration](#cicd-integration)
- [Page Object Model](#page-object-model)
- [Contributing](#contributing)

## ✨ Features

- **Page Object Model (POM)** - Maintainable and reusable test architecture
- **Cross-browser testing** - Chrome, Firefox, and WebKit support
- **Parallel execution** - Fast test runs with pytest-xdist
- **HTML reports** - Comprehensive test reporting with screenshots
- **Auto-retry** - Configurable test retries on failure
- **CI/CD ready** - GitHub Actions workflows included
- **Nightly test runs** - Automated scheduling for continuous testing
- **Environment-based config** - Easy configuration management

## 📁 Project Structure

```
energyinsite_test_suite/
├── energyinsite-tests/
│   ├── pages/                    # Page Object Models
│   │   ├── __init__.py
│   │   ├── base_page.py         # Base page with common methods
│   │   ├── dashboard_page.py    # Dashboard page objects
│   │   ├── forecast_page.py     # Forecast page objects
│   │   ├── location_page.py     # Location page objects
│   │   └── login_page.py        # Login page objects
│   ├── tests/                    # Test suites
│   │   ├── __init__.py
│   │   ├── conftest.py          # Pytest fixtures
│   │   ├── test_dashboard.py    # Dashboard tests
│   │   ├── test_forecast.py     # Forecast tests
│   │   ├── test_location.py     # Location tests
│   │   └── test_login.py        # Login tests
│   ├── reports/                  # Test reports and screenshots
│   ├── mcp/                      # MCP server integration
│   ├── .env                      # Environment configuration
│   ├── .env.example              # Example environment file
│   ├── pytest.ini                # Pytest configuration
│   ├── requirements.txt          # Python dependencies
│   └── README.md                 # Project documentation
├── .github/
│   └── workflows/
│       ├── nightly-tests.yml     # Nightly test workflow
│       └── pr-tests.yml          # Pull request test workflow
├── .gitignore
└── README.md                     # This file
```

## 📦 Prerequisites

- **Python 3.12+**
- **Node.js 18+** (for Playwright browsers)
- **Git**
- **Mock EnergyInsite App** running on port 8000

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/energyinsite-test-suite.git
cd energyinsite-test-suite
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
cd energyinsite-tests
pip install -r requirements.txt
```

### 4. Install Playwright Browsers

```bash
playwright install chromium
# Optional: Install other browsers
playwright install firefox webkit
```

### 5. Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your configuration
# Update BASE_URL, credentials, etc.
```

## ⚙️ Configuration

### Environment Variables (.env)

```env
# Application URL
BASE_URL=http://127.0.0.1:8000

# Test Credentials
TEST_EMAIL=test@energyinsite.com
TEST_PASSWORD=password123

# Browser Configuration
HEADLESS=true
BROWSER=chromium

# Test Execution
PARALLEL_WORKERS=2
TEST_TIMEOUT=60000

# Reporting
SCREENSHOT_ON_FAILURE=true
SCREENSHOT_DIR=reports/screenshots
```

## 🧪 Running Tests

### Run All Tests

```bash
pytest tests/ -v --html=reports/report.html --self-contained-html
```

### Run Specific Test Suite

```bash
# Dashboard tests
pytest tests/test_dashboard.py -v

# Login tests  
pytest tests/test_login.py -v

# Forecast tests
pytest tests/test_forecast.py -v
```

### Run with Markers

```bash
# Smoke tests only
pytest tests/ -v -m smoke

# Critical path tests
pytest tests/ -v -m critical

# Regression tests
pytest tests/ -v -m regression
```

### Parallel Execution

```bash
# Run with 2 workers
pytest tests/ -v -n 2

# Run with 4 workers
pytest tests/ -v -n 4
```

### Run with Auto-Retry

```bash
# Retry failed tests twice
pytest tests/ -v --reruns 2 --reruns-delay 1
```

### Run in Headed Mode (Visual)

```bash
pytest tests/ -v --headed --slowmo 1000
```

### Run Specific Test

```bash
pytest tests/test_dashboard.py::TestDashboard::test_dashboard_loads_after_login -v
```

## 📊 Test Reports

### HTML Reports

After running tests, open the HTML report:

```bash
# Windows
start reports/report.html

# Linux
xdg-open reports/report.html

# Mac
open reports/report.html
```

### Screenshots

Failed test screenshots are automatically saved to:
```
reports/screenshots/test_name[browser].png
```

### Video Recording

Enable video recording in `.env`:
```env
VIDEO_ON_FAILURE=true
VIDEO_DIR=reports/videos
```

## 🔄 CI/CD Integration

### GitHub Actions

This repository includes pre-configured GitHub Actions workflows:

#### 1. Nightly Tests (`nightly-tests.yml`)

Runs automatically every night at 2 AM UTC:

```yaml
on:
  schedule:
    - cron: '0 2 * * *'  # Daily at 2 AM UTC
  workflow_dispatch:      # Manual trigger
```

#### 2. Pull Request Tests (`pr-tests.yml`)

Runs on every pull request:

```yaml
on:
  pull_request:
    branches: [ main, develop ]
```

### View Test Results

1. Go to your GitHub repository
2. Click on "Actions" tab
3. Select a workflow run
4. View test results and download artifacts

### Manual Trigger

You can manually trigger nightly tests:

1. Go to "Actions" tab
2. Select "Nightly Tests" workflow
3. Click "Run workflow"

## 🏗️ Page Object Model

### Base Page

All page objects inherit from `BasePage`:

```python
from pages.base_page import BasePage

class MyPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
```

Common methods available:
- `navigate_to(path)` - Navigate to URL
- `click(selector)` - Click element
- `fill(selector, value)` - Fill input
- `get_text(selector)` - Get element text
- `wait_for_selector(selector)` - Wait for element
- `assert_element_visible(selector)` - Assert visibility

### Creating New Page Objects

1. Create new file in `pages/` directory
2. Inherit from `BasePage`
3. Define locators as class variables
4. Implement page-specific methods

Example:

```python
from pages.base_page import BasePage

class NewPage(BasePage):
    # Locators
    HEADING = 'h1'
    BUTTON = '#submitBtn'
    
    def __init__(self, page):
        super().__init__(page)
    
    def navigate(self):
        self.navigate_to('new-page.html')
    
    def click_button(self):
        self.click(self.BUTTON)
```

## 🧑‍💻 Contributing

### Running Tests Before Commit

```bash
# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=pages --cov=tests --cov-report=html
```

### Code Style

This project follows PEP 8 guidelines:

```bash
# Check code style
flake8 pages/ tests/

# Format code
black pages/ tests/
```

### Adding New Tests

1. Create test file in `tests/` directory
2. Use descriptive test names
3. Follow AAA pattern (Arrange, Act, Assert)
4. Add appropriate markers (@pytest.mark.smoke, etc.)
5. Update documentation

Example:

```python
import pytest
from pages.my_page import MyPage

@pytest.mark.smoke
def test_my_feature(authenticated_page, base_url):
    """Test my feature description"""
    # Arrange
    page = MyPage(authenticated_page)
    
    # Act
    page.navigate()
    page.perform_action()
    
    # Assert
    assert page.verify_result()
```

## 📝 Test Markers

Available pytest markers:

- `@pytest.mark.smoke` - Quick smoke tests
- `@pytest.mark.regression` - Full regression suite
- `@pytest.mark.critical` - Critical path tests
- `@pytest.mark.auth` - Tests requiring authentication
- `@pytest.mark.public` - Tests for public pages
- `@pytest.mark.slow` - Slow-running tests

## 🐛 Troubleshooting

### Tests Failing with Connection Errors

**Problem:** `ERR_CONNECTION_REFUSED`

**Solution:**
1. Ensure mock app server is running on port 8000
2. Check BASE_URL in `.env`
3. Reduce parallel workers in `.env`

### Browser Installation Issues

**Problem:** Browsers not found

**Solution:**
```bash
playwright install chromium --force
```

### Timeout Errors

**Problem:** Tests timing out

**Solution:**
1. Increase timeout in `.env`: `TEST_TIMEOUT=60000`
2. Run with fewer parallel workers
3. Check network connectivity

### Screenshots Not Saving

**Problem:** Screenshots not generated

**Solution:**
1. Ensure `reports/screenshots/` directory exists
2. Check `SCREENSHOT_ON_FAILURE=true` in `.env`
3. Verify write permissions

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Playwright team for excellent testing framework
- pytest community for powerful testing tools
- EnergyInsite team for the application

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Contact: your.email@example.com
- Documentation: https://github.com/YOUR_USERNAME/energyinsite-test-suite/wiki

## 🔗 Useful Links

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [Page Object Model Pattern](https://playwright.dev/python/docs/pom)
- [GitHub Actions](https://docs.github.com/en/actions)

---

**Last Updated:** November 2025
