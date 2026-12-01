# Personal Finance Tracker

## Project Overview

Personal Finance Tracker is a Python-based desktop application designed to help users manage their personal finances. It allows users to record income and expenses, organise transactions into categories, set monthly budgets, analyse spending patterns, and convert currencies.

The application uses SQLite for data storage and provides a graphical user interface built with CustomTkinter.

## Features

- **Transaction Management:** Add, view, edit and delete income and expense transactions.
- **Budget Management:** Create monthly budgets for different spending categories and monitor budget usage.
- **Financial Dashboard:** View total income, total expenses and available balance.
- **Spending Analytics:** Analyse monthly expenses and category-wise spending.
- **Data Visualisation:** Display spending trends using Matplotlib charts.
- **Currency Conversion:** Convert currencies using an external exchange-rate API.
- **Data Export:** Export transaction records into JSON and CSV files.
- **Data Import:** Import previously exported transaction records from JSON files.
- **Database Management:** Store transactions and budgets using SQLite.
- **Unit Testing:** Test important database operations using Pytest.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| CustomTkinter | Graphical user interface |
| SQLite | Database management |
| Pandas | Data handling and analysis |
| Matplotlib | Data visualisation |
| Requests | External API communication |
| Exchange Rate API | Currency conversion |
| JSON | Data import and export |
| CSV | Data export |
| Pytest | Unit testing |

## Project Structure

```text
PersonalFinanceTracker/
│
├── database/
│   └── database.py
│
├── models/
│   ├── transaction.py
│   └── budget.py
│
├── services/
│   ├── finance_service.py
│   ├── analytics_service.py
│   ├── currency_service.py
│   └── file_service.py
│
├── gui/
│   ├── dashboard.py
│   ├── transactions.py
│   └── budgets.py
│
├── reports/
│   └── charts.py
│
├── tests/
│   └── test_finance.py
│
├── data/
│   └── settings.json
│
├── main.py
├── requirements.txt
├── README.md
└── finance.db
```

## Installation and Setup

1. Clone or download the project repository.

2. Open the project folder in VS Code.

3. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

4. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Run the following command from the project directory:

```bash
python main.py
```

The application will open the Personal Finance Tracker dashboard.

## Running Unit Tests

Run the following command to execute the automated tests:

```bash
python -m pytest -v
```

The test suite covers transaction operations, budget management and category-wise spending calculations.

## Database

The application uses SQLite to store financial transactions and monthly budgets. The database tables are created automatically when the application starts.

## External API

The application uses the ExchangeRate-API service to retrieve currency exchange rates and support currency conversion. An internet connection is required for this feature.

## Conclusion

The Personal Finance Tracker provides an integrated solution for managing personal income, expenses and budgets. It combines object-oriented programming, database operations, file handling, API integration, data analysis and graphical visualisation in a desktop application.