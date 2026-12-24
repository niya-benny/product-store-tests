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
- **Git** – Version control

## Project Structure

```text
Automate_ProductStore/
│
├── pages/
│   ├── home_page.py
│   ├── product_page.py
│   ├── cart_page.py
│   └── checkout_page.py
│
├── tests/
│   ├── test_auth.py
│   ├── test_cart.py
│   ├── test_navigation.py
│   ├── test_checkout.py
│   ├── test_homepage.py
│   └── test_products_data.py
│
├── data/
│   └── products.csv
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
├── README.md
└── report.html
```

## Test Coverage

### Part A – Functional Testing

The functional test cases cover:

- User signup and login validation.
- Homepage slideshow navigation.
- Browser back navigation.
- Adding products to the cart.
- Verifying cart totals.
- Deleting products from the cart.
- Checkout form mandatory-field validation.
- Purchase confirmation details.
- Placing an order with an empty cart.


## Playwright Codegen

Used Playwright Codegen to record an initial test script for the Demoblaze website.

### Recording

Started the Codegen tool using:

```bash
playwright codegen --target python https://www.demoblaze.com/
```

Performed a sample shopping and checkout workflow:
- Opened the Demoblaze website.
- Selected Samsung Galaxy S6.
- Added the product to the cart.
- Opened the cart.
- Proceeded to checkout.
- Filled in the checkout details.
- Completed the purchase.

### Code Cleanup and Refactoring

The automatically generated script was used only as a first draft. It was manually reviewed and refactored into the existing Page Object Model (POM) structure.

- Reused existing page classes: `HomePage`, `ProductPage`, `CartPage`, and `CheckoutPage`.
- Replaced unnecessary browser setup code with the existing pytest fixture.
- Removed redundant interactions and repeated locator statements.
- Used readable Playwright locators and reusable page methods.
- Added an assertion to verify the purchase confirmation.

### Final Implementation

The cleaned-up test is available in:

`tests/test_codegen_flow.py`

### Test Result

The cleaned-up Codegen-based test was executed successfully.

**Result:** 1 passed (Chromium).

### Part B – Data-Driven Testing

Product details are maintained in `data/products.csv`.

The tests use Pytest parametrization to validate all 15 products.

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

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/niya-benny/product-store-tests
cd Automate_ProductStore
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
playwright install chromium
```

## Running the Tests

Run the complete test suite:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_cart.py -v
```

Run data-driven product tests:

```bash
pytest tests/test_products_data.py -v
```

Run category-filter tests:

```bash
pytest tests/test_products_data.py -k category -v
```

## Generating the HTML Report

Execute the following command:

```bash
pytest --html=report.html --self-contained-html --screenshot=only-on-failure
```

Open `report.html` in a browser to view the test execution report.

## Test Execution Results

Latest full test execution:

- Total test cases: 33
- Passed: 26
- Failed: 7
- Execution time: 239.76 seconds

The seven failures correspond to application defects identified during functional testing.

## Defects Identified

The following issues were observed during testing:

1. Browser Back navigation requires an additional click.
2. Checkout succeeds when the Country field is empty.
3. Checkout succeeds when the City field is empty.
4. Checkout succeeds when the Month field is empty.
5. Checkout succeeds when the Year field is empty.
6. Purchase confirmation displays an incorrect date.
7. An order can be placed with an empty cart.

These failures were retained intentionally to document the defects observed in the application.

## Important Notes

- The project uses the Page Object Model (POM) design pattern.
- Data-driven testing is implemented using CSV files and Pytest parametrization.
- Playwright auto-waiting and Pytest `expect()` assertions are used instead of `time.sleep()`.
- Only test card numbers are used during checkout testing.
- The project targets a public demo website. Test execution should be limited to reasonable intervals.



## Part D – Continuous Integration (GitHub Actions)

Implemented Continuous Integration (CI) using GitHub Actions to automatically execute the Playwright test suite whenever code is pushed to the `main` branch or a pull request is created targeting `main`.

### Workflow Configuration

The workflow is defined in:

`.github/workflows/tests.yml`

### CI Pipeline Steps

1. **Checkout Repository:** Retrieves the latest project code from GitHub.
2. **Set Up Python:** Configures Python 3.12.
3. **Install Dependencies:** Installs the required Python packages from `requirements.txt`.
4. **Install Playwright:** Installs Chromium and its required dependencies.
5. **Execute Tests:** Runs the pytest suite using Chromium.
6. **Generate HTML Report:** Creates a self-contained HTML test report.
7. **Upload Artifact:** Uploads the HTML report to GitHub Actions for download.

### Workflow Triggers

- Push to the `main` branch.
- Pull requests targeting the `main` branch.

### Test Report

The generated HTML report is uploaded as a GitHub Actions artifact named:

`playwright-html-report`

To access the report:

1. Open the GitHub repository.
2. Navigate to the **Actions** tab.
3. Select the latest workflow run.
4. Find the **Artifacts** section.
5. Download `playwright-html-report`.
6. Extract the downloaded ZIP file and open `report.html`.

### Execution Result

The first GitHub Actions workflow execution completed and successfully uploaded the HTML report.

The workflow reported a failure because the test suite detected the previously identified application defects. These failures are intentionally retained to document the defects rather than modifying the assertions to make the suite pass.

### Benefits of CI

- Automatically executes tests after code changes.
- Helps identify regressions early.
- Provides an HTML report for reviewing test results.
- Makes test execution consistent through a GitHub-hosted environment.



## Part E – Performance Testing

Implemented a basic performance testing script using Playwright to measure product-page loading time across 20 iterations.

### Implementation

- Used Playwright with Python to navigate to the product page.
- Used `time.perf_counter()` to measure elapsed time.
- Repeated the measurement 20 times.
- Saved the measurements in a CSV file.
- Used pandas to calculate performance statistics.
- Used Matplotlib to generate a load-time distribution histogram.

### Performance Results

| Metric | Result |
|---|---:|
| Number of iterations | 20 |
| Average load time | 1115.69 ms |
| Median load time | 961.01 ms |
| 95th percentile | 1961.66 ms |
| Minimum load time | 447.56 ms |
| Maximum load time | 2210.40 ms |

### Generated Files

- `tests/test_performance.py` – Performance measurement test.
- `analyze_performance.py` – Performance analysis script.
- `data/performance_results.csv` – Raw measurements.
- `data/performance_distribution.png` – Load-time distribution graph.

### Observation

The median product-page transition time was approximately 961 ms. Some iterations recorded considerably higher times, indicating variability in observed loading performance.

These results represent browser-observed timings under the test conditions and are not a dedicated server-side performance benchmark.

## Author

Developed as part of a test automation assignment using Python, Playwright, and Pytest.
