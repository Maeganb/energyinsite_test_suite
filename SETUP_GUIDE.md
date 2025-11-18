# 🚀 EnergyInsite Test Suite - Setup Guide

## Quick Start

This guide will help you set up the repository and get tests running locally and in CI/CD.

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.12+** installed
- **Git** installed
- **GitHub account** (for CI/CD)
- **Mock EnergyInsite App** running on port 8000

## 🎯 Step 1: Initialize Git Repository

```bash
cd C:\Users\maega\Downloads\energyinsite_test_suite

# Initialize git
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: EnergyInsite Test Suite with Playwright"
```

## 🌐 Step 2: Create GitHub Repository

### Option A: Using GitHub CLI

```bash
# Install GitHub CLI if not installed: https://cli.github.com/

# Login to GitHub
gh auth login

# Create repository
gh repo create energyinsite-test-suite --public --source=. --remote=origin --push

# Or for private repo
gh repo create energyinsite-test-suite --private --source=. --remote=origin --push
```

### Option B: Using GitHub Web Interface

1. Go to https://github.com/new
2. Repository name: `energyinsite-test-suite`
3. Description: "Automated E2E testing suite for EnergyInsite using Playwright and Python"
4. Choose Public or Private
5. **DO NOT** initialize with README, .gitignore, or license (we already have them)
6. Click "Create repository"

Then push your code:

```bash
git remote add origin https://github.com/YOUR_USERNAME/energyinsite-test-suite.git
git branch -M main
git push -u origin main
```

## 🔐 Step 3: Configure GitHub Secrets

For CI/CD to work, you need to configure secrets:

1. Go to your repository on GitHub
2. Click **Settings** → **Secrets and variables** → **Actions**
3. Click **New repository secret**

Add these secrets:

| Secret Name | Value | Description |
|-------------|-------|-------------|
| `BASE_URL` | `http://your-test-server:8000` | URL of test environment |
| `TEST_EMAIL` | `test@energyinsite.com` | Test account email |
| `TEST_PASSWORD` | `password123` | Test account password |

Optional secrets for notifications:
- `SLACK_WEBHOOK_URL` - For Slack notifications
- `DISCORD_WEBHOOK_URL` - For Discord notifications

## ✅ Step 4: Verify GitHub Actions

1. Go to **Actions** tab in your repository
2. You should see two workflows:
   - **Nightly Test Suite**
   - **Pull Request Tests**

### Test the Workflows

#### Manual Test Run

1. Go to **Actions** tab
2. Click on "Nightly Test Suite"
3. Click **Run workflow** button
4. Select branch (main)
5. Choose browser (chromium)
6. Click **Run workflow**

#### Wait for Results

- Workflow should complete in ~2-5 minutes
- Check for ✅ green checkmark (success) or ❌ red X (failure)
- Download artifacts to view HTML reports and screenshots

## 📅 Step 5: Configure Nightly Schedule

The nightly tests are already configured to run at **2 AM UTC** daily.

To change the schedule:

1. Edit `.github/workflows/nightly-tests.yml`
2. Modify the cron expression:

```yaml
schedule:
  - cron: '0 2 * * *'  # 2 AM UTC
```

Cron examples:
- `'0 2 * * *'` - Every day at 2 AM UTC
- `'0 */6 * * *'` - Every 6 hours
- `'0 0 * * 1'` - Every Monday at midnight
- `'30 9 * * 1-5'` - Weekdays at 9:30 AM

## 🔧 Step 6: Local Development Setup

### Clone Repository (for other developers)

```bash
git clone https://github.com/YOUR_USERNAME/energyinsite-test-suite.git
cd energyinsite-test-suite
```

### Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/Mac
python3 -m venv .venv
source .venv/bin/activate
```

### Install Dependencies

```bash
cd energyinsite-tests
pip install -r requirements.txt
playwright install chromium
```

### Configure Environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### Run Tests

```bash
# All tests
pytest tests/ -v

# Dashboard tests only
pytest tests/test_dashboard.py -v

# With HTML report
pytest tests/ -v --html=reports/report.html --self-contained-html
```

## 🎨 Step 7: Customize Workflows (Optional)

### Add More Browsers

Edit `.github/workflows/nightly-tests.yml`:

```yaml
matrix:
  browser: [chromium, firefox, webkit]  # Add more browsers
```

### Add Email Notifications

1. Add email notification step to workflow
2. Use a service like SendGrid or Gmail SMTP
3. Configure secrets for email credentials

Example:

```yaml
- name: Send email notification
  if: failure()
  uses: dawidd6/action-send-mail@v3
  with:
    server_address: smtp.gmail.com
    server_port: 465
    username: ${{ secrets.EMAIL_USERNAME }}
    password: ${{ secrets.EMAIL_PASSWORD }}
    subject: "Nightly Tests Failed"
    body: "Check the GitHub Actions run for details"
    to: team@example.com
    from: ci@example.com
```

### Add Slack Notifications

Uncomment the Slack notification section in `nightly-tests.yml`:

```yaml
- name: Notify on Slack
  if: failure()
  uses: slackapi/slack-github-action@v1
  with:
    payload: |
      {
        "text": "Nightly tests failed! Check GitHub Actions for details."
      }
  env:
    SLACK_WEBHOOK_URL: ${{ secrets.SLACK_WEBHOOK_URL }}
```

## 📊 Step 8: View Test Results

### In GitHub Actions

1. Go to **Actions** tab
2. Click on a workflow run
3. Click on a job (e.g., "test")
4. View console output and test summary
5. Download artifacts:
   - Test reports (HTML)
   - Screenshots (on failure)

### Locally

```bash
# Run tests
pytest tests/ -v --html=reports/report.html --self-contained-html

# Open report (Windows)
start energyinsite-tests/reports/report.html

# Open report (Linux)
xdg-open energyinsite-tests/reports/report.html

# Open report (Mac)
open energyinsite-tests/reports/report.html
```

## 🔄 Step 9: Create Development Workflow

### Branching Strategy

```bash
# Create feature branch
git checkout -b feature/new-test

# Make changes
# ... edit files ...

# Commit changes
git add .
git commit -m "Add new test for X feature"

# Push branch
git push origin feature/new-test
```

### Create Pull Request

1. Go to GitHub repository
2. Click **Pull requests** → **New pull request**
3. Select your feature branch
4. Add description
5. Click **Create pull request**

The PR tests workflow will automatically run!

## 📝 Step 10: Best Practices

### Writing Tests

```python
@pytest.mark.smoke
def test_my_feature(authenticated_page, base_url):
    """Clear description of what is being tested"""
    # Arrange
    page = MyPage(authenticated_page)
    
    # Act
    page.perform_action()
    
    # Assert
    assert page.verify_result()
```

### Commit Messages

Follow conventional commits:
- `feat: Add new login test`
- `fix: Fix timeout in dashboard test`
- `docs: Update README with setup instructions`
- `chore: Update dependencies`
- `refactor: Improve page object structure`

### Running Tests Before Commit

```bash
# Run all tests
pytest tests/ -v

# Run smoke tests (fast)
pytest tests/ -v -m smoke

# Run with coverage
pytest tests/ --cov=pages --cov=tests
```

## 🐛 Troubleshooting

### Issue: GitHub Actions failing with connection errors

**Solution:**
- Ensure your test environment is accessible from GitHub Actions
- Consider using a publicly accessible test environment
- Or set up a self-hosted runner

### Issue: Tests pass locally but fail in CI

**Solution:**
- Check environment variables are set in GitHub Secrets
- Verify browser installation in CI
- Check for timing issues (increase timeouts in CI)

### Issue: Nightly tests not running

**Solution:**
- Check cron syntax in workflow file
- Ensure workflow is enabled (Actions → Workflows → Enable)
- Workflow must be in main/default branch to run on schedule

## 📚 Additional Resources

- [Playwright Documentation](https://playwright.dev/python/)
- [Pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Repository README](./README.md)
- [Test Fixes Summary](./energyinsite-tests/TEST_FIXES_SUMMARY.md)

## 🎉 Success Criteria

You'll know everything is set up correctly when:

✅ All 10 tests pass locally  
✅ GitHub Actions workflows appear in Actions tab  
✅ Manual workflow run completes successfully  
✅ Test reports are generated and downloadable  
✅ Pull requests trigger test runs automatically  
✅ Nightly tests run on schedule  

## 📞 Support

If you encounter issues:

1. Check the [Troubleshooting](#troubleshooting) section
2. Review test logs in GitHub Actions
3. Check the HTML test report for detailed errors
4. Open an issue on GitHub

---

**Happy Testing! 🧪**
