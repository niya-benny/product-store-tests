# Demoblaze Product Store – Test Automation

## Project Overview

This project automates the testing of the [Demoblaze Product Store](https://www.demoblaze.com/) using Python, Playwright, and Pytest.

The main objective is to validate the functionality of the online product store, including product navigation, cart operations, checkout functionality, user authentication, and product filtering.

The project follows the **Page Object Model (POM)** design pattern to improve code organization, reusability, and maintainability.

## Technologies Used

- **Python 3.12.4** – Programming language
- **Playwright** – Browser automation
- **Pytest** – Test framework
- **Pytest-HTML** – HTML test reporting
- **CSV** – Data-driven testing
- **Pandas** – Performance data analysis
- **Matplotlib** – Performance visualization
- **Git and GitHub** – Version control
- **GitHub Actions** – Continuous Integration

## Project Structure

```text
product-store-tests/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── pages/
│   ├── home_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   ├── checkout_page.py
│   └── auth_page.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_cart.py
│   ├── test_navigation.py
│   ├── test_checkout.py
│   ├── test_homepage.py
│   ├── test_products_data.py
│   ├── test_codegen_flow.py
│   └── test_performance.py
│
├── data/
│   ├── products.csv
│   ├── performance_results.csv
│   └── performance_distribution.png
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
├── analyze_performance.py
├── README.md
└── report.html
```

## Test Coverage

### Part A – Functional Testing

The functional test cases cover:

- User signup and login validation.
- Homepage slideshow navigation and image loading.
- Browser back navigation.
- Adding products to the cart.
- Verifying cart totals.
- Deleting products from the cart.
- Checkout form mandatory-field validation.
- Purchase confirmation details.
- Placing an order with an empty cart.

### Part B – Data-Driven Testing

Product details are maintained in `data/products.csv`.

Pytest parametrization is used to validate all 15 products.

The following details are verified:

- Product name.
- Product price.
- Product category.

Category filtering is also tested for:

| Category | Expected Products |
|---|---:|
| Phones | 7 |
| Laptops | 6 |
| Monitors | 2 |

Expected category counts are calculated dynamically from the CSV file.

### Part C – Test Reporting

Pytest-HTML is used to generate an HTML test report.

The report includes test execution results and failure details, with screenshots captured for failed tests.

### Part D – Continuous Integration (GitHub Actions)

Continuous Integration is implemented using GitHub Actions to automatically execute the Playwright test suite whenever code is pushed to the `main` branch or a pull request is created targeting `main`.

The workflow is defined in:

`.github/workflows/tests.yml`

The CI pipeline performs the following steps:

1. Checks out the repository.
2. Sets up Python 3.12.
3. Installs dependencies.
4. Installs Playwright Chromium and its required dependencies.
5. Executes the pytest suite.
6. Generates a self-contained HTML report.
7. Uploads the HTML report as a workflow artifact.

The generated report is uploaded as:

`playwright-html-report`

To access it:

1. Open the GitHub repository.
2. Navigate to the **Actions** tab.
3. Select the required workflow run.
4. Find the **Artifacts** section.
5. Download `playwright-html-report`.
6. Extract the ZIP file and open `report.html`.

### Part E – Performance Testing

A basic performance testing script measures product-page transition time across 20 iterations.

Implementation:

- Used Playwright with Python to navigate to product pages.
- Used `time.perf_counter()` to measure elapsed time.
- Repeated the measurement 20 times.
- Saved measurements in a CSV file.
- Used pandas to calculate performance statistics.
- Used Matplotlib to generate a load-time distribution histogram.

#### Performance Results

| Metric | Result |
|---|---:|
| Number of iterations | 20 |
| Average load time | 1115.69 ms |
| Median load time | 961.01 ms |
| 95th percentile | 1961.66 ms |
| Minimum load time | 447.56 ms |
| Maximum load time | 2210.40 ms |

These results represent browser-observed timings under the test conditions and are not a dedicated server-side performance benchmark.

## Playwright Codegen

Playwright Codegen was used to record an initial test script for the Demoblaze website.

Started using:

```bash
playwright codegen --target python https://www.demoblaze.com/
```

A sample shopping and checkout workflow was recorded:

- Opened the Demoblaze website.
- Selected Samsung Galaxy S6.
- Added the product to the cart.
- Opened the cart.
- Proceeded to checkout.
- Filled in checkout details.
- Completed the purchase.

The generated script was manually reviewed and refactored into the existing POM structure.

- Reused existing page classes.
- Replaced unnecessary browser setup with the existing pytest fixture.
- Removed redundant interactions.
- Used readable Playwright locators and reusable methods.
- Added an assertion to verify the purchase confirmation.

The final implementation is available in:

`tests/test_codegen_flow.py`

**Result:** 1 passed (Chromium).

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/niya-benny/product-store-tests.git
cd product-store-tests
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright browsers

```bash
playwright install
```

To install only Chromium:

```bash
playwright install chromium
```

## Running the Tests

### Run the default test suite

```bash
pytest -v
```

Performance tests are excluded from the default run through the configuration in `pytest.ini`.

### Run a specific test file

```bash
pytest tests/test_cart.py -v
```

### Run data-driven product tests

```bash
pytest tests/test_products_data.py -v
```

### Run category-filter tests

```bash
pytest tests/test_products_data.py -k category -v
```

### Run tests in different browsers

Chromium:

```bash
pytest --browser chromium -v
```

Firefox:

```bash
pytest --browser firefox -v
```

WebKit:

```bash
pytest --browser webkit -v
```

### Run performance tests separately

```bash
pytest tests/test_performance.py -m performance -v -s
```

## Generating the HTML Report

Execute:

```bash
pytest --html=report.html --self-contained-html --screenshot=only-on-failure
```

Open `report.html` in a browser to view the test execution report.

## Test Execution Results

Latest full-suite execution before the final targeted refinements:

| Result | Count |
|---|---:|
| Passed | 27 |
| Expected failures (XFAIL) | 7 |
| Deselected performance test | 1 |
| Total collected | 35 |

The seven expected failures correspond to known application defects identified during functional testing.

These tests use `pytest.mark.xfail(strict=True)` with bug identifiers. This documents the existing defects while ensuring that unexpected fixes to the application are detected as XPASS failures.

## Defects Identified

The following issues were observed during testing:

1. **BUG-01:** Browser Back navigation requires an additional click.
2. **BUG-02:** Checkout succeeds when the Country field is empty.
3. **BUG-03:** Checkout succeeds when the City field is empty.
4. **BUG-04:** Checkout succeeds when the Month field is empty.
5. **BUG-05:** Checkout succeeds when the Year field is empty.
6. **BUG-06:** Purchase confirmation displays an incorrect date.
7. **BUG-07:** An order can be placed with an empty cart.

These defects are documented using expected-failure markers rather than being treated as unexpected test failures.

## Important Notes

- The project uses the Page Object Model (POM) design pattern.
- Data-driven testing is implemented using CSV files and Pytest parametrization.
- Playwright auto-waiting and Pytest `expect()` assertions are used instead of unnecessary `time.sleep()` calls.
- Test card details are used during checkout testing.
- Performance tests are marked separately and excluded from the default test run.
- The project targets a public demo website. Test execution should be limited to reasonable intervals.

## Challenges and Learnings

One of the main challenges was handling asynchronous website behavior, especially during product loading, cart updates, and checkout operations.

I learned to use Playwright's auto-waiting, explicit assertions, and reusable page methods to make tests more reliable.

I also identified application defects and documented them using expected-failure markers.

If I were to approach the project again, I would establish the Page Object Model structure and test-data organization earlier, while maintaining a clear mapping between test cases, defects, and execution results.

## Performance Testing Files

- `tests/test_performance.py` – Performance measurement test.
- `analyze_performance.py` – Performance analysis script.
- `data/performance_results.csv` – Raw performance measurements.
- `data/performance_distribution.png` – Load-time distribution graph.

## Author

Developed as part of a test automation assignment using Python, Playwright, and Pytest.