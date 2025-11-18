# Quick Start - EnergyInsite Test Suite

## Prerequisites Check

✅ Python 3.8+ installed  
✅ Mock EnergyInsite app running on http://localhost:8000  
✅ Terminal/Command Prompt open  

## 5-Minute Setup

### 1. Install Dependencies (2 min)

```bash
cd energyinsite-tests

# Create virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install packages
pip install -r requirements.txt

# Install Playwright browser
playwright install chromium
```

### 2. Verify Setup (1 min)

```bash
# Check mock app is running
curl http://localhost:8000

# Expected: HTML response from mock app
```

### 3. Run Your First Test (2 min)

```bash
# Run a single smoke test
pytest tests/test_login.py::TestLogin::test_successful_login -v

# Expected output:
# test_login.py::TestLogin::test_successful_login PASSED ✓
```

## Common Commands

### Run All Smoke Tests (Fast - 1-2 min)
```bash
pytest -m smoke -v
```

### Run All Tests (5-10 min)
```bash
pytest -v
```

### Run Tests with Browser Visible
```bash
pytest --headed -v
```

### Run Specific Test File
```bash
pytest tests/test_dashboard.py -v
```

### Generate HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

## Verify Everything Works

Run this complete verification:

```bash
# 1. Run smoke tests
pytest -m smoke -v

# 2. Check results
# You should see output like:
# tests/test_login.py::TestLogin::test_login_page_loads PASSED
# tests/test_login.py::TestLogin::test_successful_login PASSED
# tests/test_dashboard.py::TestDashboard::test_dashboard_loads_after_login PASSED
# ===================== X passed in Y.YYs =====================
```

## What Tests Are Available?

**Login Tests** (test_login.py)
- ✅ Page loads correctly
- ✅ Successful login
- ✅ Invalid credentials handling
- ✅ Empty form validation
- ✅ UI elements present

**Dashboard Tests** (test_dashboard.py)
- ✅ Dashboard loads after login
- ✅ Stat cards display
- ✅ Quick links work
- ✅ Navigation to all pages
- ✅ Logout functionality

**Forecast Tests** (test_forecast.py)
- ✅ Charts render (3 charts)
- ✅ Table displays data
- ✅ Time range selector
- ✅ Scenario selector
- ✅ Refresh functionality

**Location Tests** (test_location.py)
- ✅ Map loads with markers
- ✅ Marker click shows details
- ✅ Table displays sites
- ✅ Suitability filtering
- ✅ Project type selector

## Test Markers

Run specific categories:

```bash
pytest -m smoke       # Quick critical tests
pytest -m regression  # Full test suite
pytest -m visual      # Visual tests with screenshots
pytest -m critical    # Critical path only
pytest -m auth        # Authentication tests
```

## Troubleshooting

### Mock app not running?
```bash
cd ../mock_app
python server.py
```

### Tests failing with auth issues?
```bash
rm auth.json
pytest tests/test_login.py::TestLogin::test_successful_login -v
```

### Want to see what's happening?
```bash
pytest --headed --slowmo 1000 -v
```

### Browser not installed?
```bash
playwright install chromium
```

## Next Steps

1. ✅ Run all smoke tests successfully
2. ✅ Review test results in terminal
3. ✅ Open `reports/report.html` to see HTML report
4. ✅ Look at page objects in `pages/` directory
5. ✅ Read full README.md for advanced usage

## Need Help?

- Check `README.md` for detailed documentation
- Review test examples in `tests/` directory
- Check `.env` file for configuration
- Look at `pytest.ini` for test settings

**You're ready to test! 🚀**
