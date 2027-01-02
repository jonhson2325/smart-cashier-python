# Smart Cashier V4

Smart Cashier V4 is a command-line cashier application
built with Python. It supports multiple products,
discount calculations, payment processing, input
validation, and receipt generation.

The project demonstrates modular programming,
automated testing, and clean code practices through
a practical retail transaction workflow.

## About the Project

- **Application type:** Command-line interface (CLI) application.
- **Programming language:** Python.
- **Main features:** Accept purchase data,
  calculate the total expenditure, and display
  the calculation result.
- **Engineering goal:** Apply modular programming,
  separation of concerns, input validation, automated
  testing, and clean code principles to build a
  maintainable Python application.
## Features

- **Dynamic shopping cart:** Add items to a shopping cart and update the transaction as products are selected.
- **Multiple product support:** Manage purchases containing more than one product at a time.
- **Input validation:** Validate entered product, quantity, and payment data before processing them.
- **Discount calculation:** Apply available discounts and calculate the final purchase amount.
- **Payment processing:** Calculate the customer's payment and determine the remaining balance or change.
- **Additional payments:** Accept extra payments when the existing amount is not enough to complete the transaction.
- **Payment replacement:** Replace the current payment amount with a new value during payment processing.
- **Transaction cancellation:** Cancel an ongoing transaction and reset the current purchase state.
- **Free transactions:** Allow eligible transactions to proceed without payment when no amount is due.
- **Receipt generation:** Generate a transaction receipt containing the purchased items and final payment details.
- **Persistent JSON storage:** Save completed transaction records (including nested cart items) to `transaksi.json`.
- **CSV report export:** Export flat transaction summaries to `laporan.csv` for spreadsheet and Excel reporting.

## Tech Stack

| Technology | Version | Purpose |
|---|---|---|
|Python|3.15.2|Programming Language|
|Pytest|9.2.0|Automated testing|
|Pytest-cov|7.1.0|Code Coverage|
|Ruff|0.17.8|Linting and formatting|

> **Note:** These versions are the versions used during development and testing. They are not automatically the minimum supported versions.

## Project Structure

```text
keranjang_v4.py      # Main cashier application and transaction workflow
kasir.py             # Shared cashier utilities
penyimpanan.py       # JSON transaction storage and CSV export module
test_keranjang.py    # Automated tests for the application
transaksi.json       # Saved transaction history (JSON)
laporan.csv          # Exported transaction summary report (CSV)
pyproject.toml       # Project and Ruff linter/formatter configuration
requirements-dev.txt # Development and testing dependencies
.gitignore           # Files and directories excluded from Git
README.md            # Project documentation and setup instructions
```

## Installation

### Prerequisites

- Python 3.15.2 (tested version)
- Git

### Clone the repository


```bash
git clone https://github.com/jonhson2325/smart-cashier-python.git
cd smart-cashier-python
```

### Create and activate a virtual environment

From the project directory, choose the commands for your terminal. Create `.venv` once, then run only the activation command each time you open a new terminal.

#### Windows (Command Prompt)

```bat
py -3 -m venv .venv
.venv\Scripts\activate.bat
```

#### Windows (PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks `Activate.ps1`, open Command Prompt in the project directory and run `.venv\Scripts\activate.bat` there. Alternatively, stay in PowerShell and replace `python` in the commands below with `.\.venv\Scripts\python.exe`. No execution policy change is needed.

#### Linux/macOS (Bash or Zsh)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

To verify activation, run `python -c "import sys; print(sys.executable)"`. The path should point inside the project's `.venv` directory.

### Install development dependencies

```bash
python -m pip install -r requirements-dev.txt
```

These development dependencies are needed for testing and code quality checks. They are not required to run the cashier application itself.

## Usage

Run the application from the project directory:

```bash
python keranjang_v4.py
```

Follow the prompts to complete a transaction:

1. Enter the product details.
2. Add more products if necessary.
3. Enter the discount percentage.
4. Enter the payment amount, unless the transaction is free.
5. If payment is insufficient, follow the prompts to resolve the shortfall.
6. Once the transaction succeeds, the application displays the receipt, appends the transaction to `transaksi.json`, and updates `laporan.csv`.

## example output

Open the VS Code terminal in the project folder, then run:

```bash
python keranjang_v4.py
```

The following example shows a transaction with
two products and a 10% discount.


```text
============================================================
                    SMART CASHIER V4
============================================================
Tanggal: 31-12-2026
Waktu transaksi: 00:18:06
No.     Nama Barang     Harga           Qty     Subtotal
------------------------------------------------------------
1       Kopi            Rp15,000        2       Rp30,000
2       Susu            Rp10,000        1       Rp10,000
------------------------------------------------------------
Total produk    : 2
Total Unit      : 3
------------------------------------------------------------
Total Belanja   : Rp40,000
Diskon          : 10%
nominal diskon  : Rp4,000
Total tagihan   : Rp36,000
------------------------------------------------------------
Nominal Bayar   : Rp50,000
Uang Kembali    : Rp14,000
============================================================
Status          : BERHASIL
============================================================
               Terima kasih telah berbelanja
============================================================
```

## Application Architecture

The diagram below illustrates the main transaction workflow inside `main()` in `keranjang_v4.py`.

```mermaid
flowchart TD
    Start([Start]) --> InputCart["Input shopping cart<br/>input_keranjang()"]
    InputCart --> CheckCart{"Is cart empty?<br/>(if not keranjang)"}

    CheckCart -- Yes --> EmptyMsg["Print message:<br/>'Keranjang belanja kosong.'"]
    EmptyMsg --> EndNode([End])

    CheckCart -- No --> InputDiscount["Input discount 0-100%<br/>input_angka()"]
    InputDiscount --> CalcCart["Calculate cart summary<br/>hitung_keranjang()"]
    CalcCart --> CalcDiscount["Calculate discount &<br/>display total after discount<br/>hitung_diskon()"]
    CalcDiscount --> Payment["Process payment<br/>proses_pembayaran()"]
    Payment --> CheckStatus{"Transaction status<br/>== 'berhasil'?"}

    CheckStatus -- No --> CancelTx["Cancel transaction<br/>Print 'Transaksi dibatalkan'"]
    CancelTx --> EndNode

    CheckStatus -- Yes --> BuildTx["Build transaction dictionary"]
    BuildTx --> PrintReceipt["Print receipt<br/>cetak_struk(transaksi)"]
    PrintReceipt --> SaveJSON["Save transaction to JSON<br/>simpan_transaksi(transaksi)"]
    SaveJSON --> ExportCSV["Export summary to CSV<br/>ekspor_csv()"]
    ExportCSV --> EndNode
```

## Automated Testing

This project uses `pytest` for both unit testing and integration testing.

Run the test suite with:

```bash
python -m pytest -v
```

| Test Category | Test Cases |
|---|---:|
| Discount calculation | 6 |
| Shopping cart calculation | 3 |
| Subtotal mutation | 1 |
| Payment processing | 7 |
| Cart input validation | 6 |
| Receipt generation | 4 |
| Integration testing | 5 |
| **Total** | **32** |

### Code Coverage

Measure code coverage with:

```bash
python -m pytest --cov=keranjang_v4 --cov-report=term-missing -v
```

Actual coverage result:

```text
Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
keranjang_v4.py     131      1    99%   208
-----------------------------------------------
TOTAL               131      1    99%
```

This coverage report applies to the `keranjang_v4.py` module. The only uncovered statement (line `208`) is the `main()` call inside the `if __name__ == "__main__":` guard.

## Code Quality

This project uses `Ruff` for linting and code formatting to keep the codebase clean, consistent, and maintainable.

### Linting

Check for code issues and style violations:

```bash
python -m ruff check keranjang_v4.py kasir.py test_keranjang.py
```

### Formatting Check

Verify that all project files follow consistent formatting:

```bash
python -m ruff format --check keranjang_v4.py kasir.py test_keranjang.py
```

Both the linting and formatting checks have been executed and passed without errors.

## Engineering Decisions

| Decision | Rationale |
|----------|-----------|
| List of Dictionaries | Preserves insertion order, supports structured key-value fields (`nama`, `harga`, `jumlah`, `subtotal`), and allows updating values in place, unlike a `set`, which is unordered and cannot store mutable dictionaries. |
| Modular functions | Separates responsibilities across focused functions (`input_keranjang`, `hitung_keranjang`, `hitung_diskon`, `proses_pembayaran`, and `cetak_struk`) so the code is easier to read, maintain, and unit test instead of putting everything inside `main()`. |
| Early returns | Prevent unnecessary processing and deep nesting by stopping execution immediately when the shopping cart is empty or the transaction is cancelled. |
| Discount rounding | Rounds the discount amount (`round(total_belanja * diskon / 100)`) before subtracting it from the total so rupiah amounts remain exact integers and avoid floating-point artifacts on the final bill. |
| Dictionary return values | Keeps data flow explicit and predictable by returning structured values (`status`, `nominal_bayar`, `kembalian`) instead of relying on shared global variables that make debugging and testing harder. |
| Parametrized testing | Separates test data from test logic so multiple scenarios can be verified cleanly with less duplication and easier test maintenance. |
| Mocking user input | Replaces `builtins.input` during automated tests to simulate CLI prompts deterministically without requiring manual keyboard interaction. |
| Main guard | Wraps `main()` inside `if __name__ == "__main__":` so importing functions from `keranjang_v4.py` (such as in `test_keranjang.py`) does not automatically launch the interactive program. |
| Dual-format persistence | Stores full nested transactions in `transaksi.json` (preserving cart item arrays and data types) while exporting flat summary rows to `laporan.csv` for spreadsheet tools like Excel. |

## Future Improvements

Planned enhancements for future versions of Smart Cashier:

- [x] JSON-based transaction storage for saving and reviewing past purchases.
- [x] CSV receipt export for easier reporting and spreadsheet integration.
- [ ] SQLite database integration to support persistent and queryable transaction records.
- [ ] Product inventory management to track stock levels automatically after each sale.
- [ ] Continuous integration (CI) with GitHub Actions to run `pytest` and `ruff` automatically on every push and pull request.
- [ ] REST API built with FastAPI to expose cashier and transaction endpoints beyond the CLI.
- [ ] Sales analytics dashboard to visualize revenue, top-selling products, and discount trends.

## Author

Developed by [HD](https://github.com/jonhson2325)
as part of an ongoing AI Engineering learning journey.
