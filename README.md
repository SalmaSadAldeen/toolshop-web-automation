# Toolshop Web Automation Framework

Automated end-to-end web testing framework for **Practice Software Testing — Toolshop** (`https://practicesoftwaretesting.com`) built with **Selenium**, **pytest**, and **Page Object Model (POM)**.

## Project Structure

toolshop-web-automation/
├── .github/workflows/ # GitHub Actions CI pipeline (Chrome & Firefox matrix)
├── config/ # Settings, timeouts, BASE_URL override, environment config
├── core/ # BasePage (explicit waits & stale retry), driver factory
├── data/ # External JSON test data (test_data.json, users.json)
├── drivers/ # Local driver binaries (gitignored)
├── logs/ # Worker-aware execution logs (run_gw0.log, run_gw1.log, ...)
├── pages/ # Page Object classes (locators & actions only)
├── reports/ # Generated HTML reports, JUnit XML, failure screenshots
├── tests/ # pytest test suites & conftest.py fixtures
├── utils/ # Logger utility (console + per-worker file handler)
├── pytest.ini # Registered markers, strict-markers, default report options
└── README.md

## Setup

1. Create and activate a virtual environment, then install dependencies:
   `python -m venv .venv`
   `.venv\Scripts\Activate.ps1`
   `pip install -r requirements.txt`
2. Local driver fallback (optional, Windows): place a matching `chromedriver.exe` in `drivers\chromedriver.exe` (excluded from Git via `.gitignore`).
3. Test credentials & target URL are read from environment variables (never hardcoded in test assertions):
   - Default `BASE_URL`: `https://practicesoftwaretesting.com`
   - Shared demo user: `customer@practicesoftwaretesting.com` / `welcome01` (`TEST_USER_EMAIL` / `TEST_USER_PASSWORD`)

## Running Suites

- **Smoke suite (Chrome, headless):**
  `pytest -m smoke --browser chrome --headless`
- **Smoke suite (Firefox, headless):**
  `pytest -m smoke --browser firefox --headless`
- **Full parallel run (`-n 2`):**
  `pytest -n 2 --browser chrome --headless`
- **Local Windows run with pre-downloaded driver:**
  `$env:CHROME_DRIVER_PATH="C:\Users\user\toolshop-web-automation\drivers\chromedriver.exe"`
  `pytest tests/test_inventory.py --browser chrome -o addopts=""`

_(Default reports are configured in `pytest.ini`: `reports/report.html` self-contained HTML report with failure screenshots, and `reports/junit.xml`.)_

## Flaky Handling (5 Lines)

During execution against the live Toolshop site, `ProductDetailPage` initially raised `AttributeError` by calling a missing `wait_for_visible` helper instead of `BasePage.type()`, which already provides explicit waits and stale-element retries. After fixing the POM method, live runs still encountered `ReadTimeoutError` and renderer `TimeoutException` on `driver.get(BASE_URL)` due to Cloudflare protection and slow responses. Adding `driver.set_page_load_timeout(25)` in `core/driver_factory.py` bounded hangs from minutes to ~28 seconds. All tests rely exclusively on explicit waits (`WebDriverWait`) without `time.sleep()`. In GitHub Actions CI, `BASE_URL` points to a local Python HTTP fixture server serving minimal `data-test` HTML routes so smoke tests stay fast and deterministic across Chrome and Firefox.

## Reporting & CI Evidence

- **GitHub Actions CI Workflow:** `.github/workflows/` triggers on `push` and `pull_request` to `main`, runs `smoke` tests in parallel (`-n 2 --reruns 1`) across **Chrome** and **Firefox**, and uploads `reports/` and `logs/` as artifacts with `if: always()`.
- **Latest Green CI Run (`#11`, commit `10c01d9`):**
  - `smoke-tests (chrome)` — Passed in 30s (tests step: 13s)
  - `smoke-tests (firefox)` — Passed
  - Total workflow run time: 38s

### Screenshots

- **Green CI Run Summary (Chrome & Firefox):**
  ![CI Run #11 Green](docs/ci_run_green.png)
- **GitHub Actions Workflow Overview (`#11`):**
  ![GitHub Actions Overview](docs/ci_actions_overview.png)
- **Passing HTML Report:**
  <!-- Add screenshot of reports/report.html here -->

## How I Used AI

1. **Diagnosing CI & local driver hangs:** Asked how to fix `NoSuchDriverException` and `ReadTimeoutError` in Selenium + pytest. _What was wrong or missing:_ Initial suggestions assumed reruns alone would stabilize live runs without bounding page-load hangs. _How I fixed it:_ Added a local `drivers\chromedriver.exe` fallback and `driver.set_page_load_timeout(25)` in `core/driver_factory.py`.
2. **Fixing `AttributeError` in `ProductDetailPage`:** Asked why `test_add_product_to_cart_with_quantity` failed on `set_quantity`. _What was wrong or missing:_ The draft called `self.wait_for_visible(...)`, which did not exist on `BasePage`. _How I fixed it:_ Replaced it with `self.type(self.QUANTITY_INPUT, str(quantity))` to reuse `BasePage`'s explicit wait and stale-element retry helper.
3. **Stabilizing GitHub Actions CI:** Asked how to achieve a green CI run despite Cloudflare blocking headless runners on `practicesoftwaretesting.com`. _What was wrong or missing:_ The first workflow edit left a duplicate step with broken YAML indentation and served only `index.html` (missing `/auth/login`). _How I fixed it:_ Cleaned up the workflow YAML, added a lightweight Python fixture server in CI serving `/`, `/auth/login`, and `/products/...`, and kept `BASE_URL` configurable via environment variables.
