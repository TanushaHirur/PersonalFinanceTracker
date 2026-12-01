
# Import the GUI class used to launch the application.
from gui.dashboard import FinanceDashboard

# Import date to work with dates and the current date.
from datetime import date

# Import the database and the models used by the application.
from database.database import Database
from models.transaction import Transaction
from models.budget import Budget

# Import the services that handle the application's main operations.
from services.finance_service import FinanceService
from services.file_service import FileService
from services.currency_service import CurrencyService
from services.analytics_service import AnalyticsService

# Import the service used to display charts.
from reports.charts import ChartService


# ---------------- INITIALISE DATABASE AND SERVICES ----------------

# Define the name of the database file.
DATABASE_NAME = "finance.db"

# Create a database object using the database file.
database = Database(DATABASE_NAME)

# Create the required database tables.
database.create_table()

# Create the service that handles transactions and budgets.
finance = FinanceService(database)

# Create the service that handles importing and exporting files.
file_service = FileService()

# Create the service that handles currency conversion.
currency_service = CurrencyService()

# Create the service that calculates financial analytics.
analytics = AnalyticsService()

# Create the service that displays financial charts.
chart_service = ChartService()


# ---------------- ADD NEW TRANSACTION ----------------

# This function allows the user to add income or an expense.
def add_new_transaction():
    """Add a new income or expense transaction."""

    print("\nADD NEW TRANSACTION")
    print("-------------------")

    # Ask the user to enter the transaction type.
    # Convert the input to lowercase to make validation easier.
    transaction_type = input(
        "Enter type (income/expense): "
    ).strip().lower()

    # Check whether the transaction type is valid.
    if transaction_type not in ("income", "expense"):
        print("Invalid transaction type.")
        return

    # Try to read the amount and convert it into a number.
    try:
        amount = float(input("Enter amount (EUR): "))

        # Check that the amount is greater than zero.
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    # Handle invalid numeric input.
    except ValueError:
        print("Please enter a valid numeric amount.")
        return

    # Ask the user for the transaction category.
    category = input("Enter category: ").strip()

    # Ask the user for a transaction description.
    description = input("Enter description: ").strip()

    # Check that both category and description are provided.
    if not category or not description:
        print("Category and description cannot be empty.")
        return

    # Ask for the transaction date.
    # If the user does not enter a date, today's date will be used.
    transaction_date = input(
        f"Enter date (YYYY-MM-DD) or press Enter for today [{date.today()}]: "
    ).strip()

    # Use today's date if the user leaves the input empty.
    if not transaction_date:
        transaction_date = str(date.today())

    # Convert the entered date into a date object.
    try:
        transaction_date = date.fromisoformat(transaction_date)

    # Handle an incorrectly formatted date.
    except ValueError:
        print("Invalid date. Please use YYYY-MM-DD.")
        return

    # Create the transaction and save it to the database.
    try:
        transaction = Transaction(
            transaction_type,
            amount,
            category,
            description,
            transaction_date,
            "EUR"
        )

        # Save the transaction using the FinanceService.
        finance.add_transaction(transaction)

        # Inform the user that the transaction was saved.
        print("\nTransaction added successfully!")

    # Handle errors related to transaction creation.
    except (ValueError, TypeError) as error:
        print(f"Unable to add transaction: {error}")


# ---------------- DISPLAY FINANCIAL SUMMARY ----------------

# This function displays income, expenses and balance.
def display_summary():
    """Display total income, expenses and remaining balance."""

    # Retrieve the financial summary from the service.
    summary = finance.get_financial_summary()

    # Display the summary heading.
    print("\nPERSONAL FINANCE SUMMARY")
    print("=" * 35)

    # Display the total income.
    print(f"Total Income:      EUR {summary['total_income']:.2f}")

    # Display the total expenses.
    print(f"Total Expenses:    EUR {summary['total_expenses']:.2f}")

    # Display the remaining balance.
    print(f"Remaining Balance: EUR {summary['balance']:.2f}")

    # Display a separator line.
    print("=" * 35)


# ---------------- DISPLAY TRANSACTIONS ----------------

# This function displays all saved transactions.
def display_transactions():
    """Display all saved transactions."""

    # Retrieve all transactions from the database.
    transactions = finance.get_all_transactions()

    # Display the transaction history heading.
    print("\nTRANSACTION HISTORY")
    print("=" * 105)

    # Check whether there are any transactions.
    if not transactions:
        print("No transactions found.")
        return

    # Display the column headings.
    print(
        f"{'ID':<5}"
        f"{'TYPE':<12}"
        f"{'AMOUNT':<14}"
        f"{'CATEGORY':<18}"
        f"{'DESCRIPTION':<25}"
        f"{'DATE':<16}"
        f"{'CURRENCY':<10}"
    )

    # Display a separator line.
    print("-" * 105)

    # Process and display each transaction.
    for transaction in transactions:

        # Extract the values from the transaction row.
        (
            transaction_id,
            transaction_type,
            amount,
            category,
            description,
            transaction_date,
            currency
        ) = transaction

        # Display the transaction details in formatted columns.
        print(
            f"{transaction_id:<5}"
            f"{transaction_type:<12}"
            f"{amount:<14.2f}"
            f"{category:<18}"
            f"{description[:23]:<25}"
            f"{transaction_date:<16}"
            f"{currency:<10}"
        )

    # Display a separator after the transaction list.
    print("=" * 105)


# ---------------- ADD MONTHLY BUDGET ----------------

# This function allows the user to create or update a budget.
def add_monthly_budget():
    """Create or update a monthly budget for a category."""

    print("\nSET MONTHLY BUDGET")
    print("------------------")

    # Ask the user for the expense category.
    category = input("Enter expense category: ").strip()

    # Check that the category is not empty.
    if not category:
        print("Category cannot be empty.")
        return

    # Ask the user for the monthly budget limit.
    try:
        monthly_limit = float(
            input("Enter monthly budget limit (EUR): ")
        )

        # Check that the budget amount is positive.
        if monthly_limit <= 0:
            print("Budget must be greater than zero.")
            return

    # Handle invalid numeric input.
    except ValueError:
        print("Please enter a valid numeric amount.")
        return

    # Get the current date to use as the default month and year.
    current_date = date.today()

    # Ask the user for the month.
    # The current month is used if the input is empty.
    month_input = input(
        f"Enter month (1-12) or press Enter for {current_date.month}: "
    ).strip()

    # Ask the user for the year.
    # The current year is used if the input is empty.
    year_input = input(
        f"Enter year or press Enter for {current_date.year}: "
    ).strip()

    # Convert the month and year into integers.
    try:
        month = int(month_input) if month_input else current_date.month
        year = int(year_input) if year_input else current_date.year

        # Check whether the month is within the valid range.
        if month < 1 or month > 12:
            print("Month must be between 1 and 12.")
            return

        # Check whether the year is valid.
        if year < 1900:
            print("Please enter a valid year.")
            return

    # Handle invalid month or year input.
    except ValueError:
        print("Please enter valid month and year values.")
        return

    # Create a Budget object using the entered details.
    budget = Budget(category, monthly_limit, month, year)

    # Save the budget using the FinanceService.
    if finance.add_budget(budget):
        print("\nMonthly budget saved successfully!")


# ---------------- DISPLAY MONTHLY BUDGETS ----------------

# This function displays budgets and their spending status.
def display_monthly_budgets():
    """Display monthly budgets and their spending status."""

    # Get the current date for default values.
    current_date = date.today()

    # Ask the user to select a month.
    month_input = input(
        f"Enter month (1-12) or press Enter for {current_date.month}: "
    ).strip()

    # Ask the user to select a year.
    year_input = input(
        f"Enter year or press Enter for {current_date.year}: "
    ).strip()

    # Convert the month and year into integers.
    try:
        month = int(month_input) if month_input else current_date.month
        year = int(year_input) if year_input else current_date.year

        # Validate the month and year.
        if month < 1 or month > 12 or year < 1900:
            print("Please enter a valid month and year.")
            return

    # Handle invalid input.
    except ValueError:
        print("Please enter valid month and year values.")
        return

    # Retrieve budgets for the selected month and year.
    budgets = finance.get_monthly_budgets(month, year)

    # Display the budget report heading.
    print(f"\nMONTHLY BUDGET REPORT - {month:02d}/{year}")
    print("=" * 90)

    # Check whether budgets exist for the selected period.
    if not budgets:
        print("No budgets found for this month.")
        return

    # Display the column headings.
    print(
        f"{'CATEGORY':<18}"
        f"{'LIMIT (EUR)':<16}"
        f"{'SPENT (EUR)':<16}"
        f"{'REMAINING':<16}"
        f"{'STATUS':<20}"
    )

    # Display a separator line.
    print("-" * 90)

    # Process each saved budget.
    for budget_record in budgets:

        # Extract the budget details from the database row.
        (
            budget_id,
            category,
            monthly_limit,
            budget_month,
            budget_year
        ) = budget_record

        # Create a Budget object using the saved details.
        budget = Budget(
            category,
            monthly_limit,
            budget_month,
            budget_year
        )

        # Calculate spending, remaining amount and budget status.
        status = finance.get_budget_status(budget)

        # Display the budget information.
        print(
            f"{category:<18}"
            f"{monthly_limit:<16.2f}"
            f"{status['total_spent']:<16.2f}"
            f"{status['remaining']:<16.2f}"
            f"{status['status']:<20}"
        )

        # Display the percentage of the budget that has been used.
        print(
            f"  Budget usage: {status['usage_percentage']:.1f}%"
        )

    # Display a separator line.
    print("=" * 90)


# ---------------- EXPORT TRANSACTIONS TO JSON ----------------

# This function exports all transactions to a JSON file.
def export_transactions_json():
    """Export all transactions to a JSON file."""

    # Retrieve all transactions from the database.
    transactions = finance.get_all_transactions()

    # Check whether there are any transactions to export.
    if not transactions:
        print("\nNo transactions available to export.")
        return

    # Export the transactions using the FileService.
    if file_service.export_to_json(transactions):
        print("JSON file location: data/transactions.json")


# ---------------- EXPORT TRANSACTIONS TO CSV ----------------

# This function exports all transactions to a CSV file.
def export_transactions_csv():
    """Export all transactions to a CSV file."""

    # Retrieve all transactions from the database.
    transactions = finance.get_all_transactions()

    # Check whether there are any transactions to export.
    if not transactions:
        print("\nNo transactions available to export.")
        return

    # Export the transactions using the FileService.
    if file_service.export_to_csv(transactions):
        print("CSV file location: data/transactions.csv")


# ---------------- IMPORT TRANSACTIONS FROM JSON ----------------

# This function imports transactions and skips duplicate records.
def import_transactions_json():
    """Import transactions from JSON and skip duplicates."""

    print("\nIMPORT TRANSACTIONS FROM JSON")
    print("-----------------------------")

    # Read transaction data from the JSON file.
    imported_data = file_service.import_from_json()

    # Check whether the JSON file contains transaction data.
    if not imported_data:
        print("No transactions found in the JSON file.")
        return

    # Retrieve transactions that already exist in the database.
    existing_transactions = finance.get_all_transactions()

    # Create a set to store transaction details for duplicate checking.
    existing_keys = set()

    # Process each existing transaction.
    for item in existing_transactions:

        # Create a key using the transaction's main details.
        # This key helps identify duplicate transactions.
        key = (
            item[1],
            float(item[2]),
            item[3],
            item[4],
            str(item[5])[:10],
            item[6]
        )

        # Store the key in the set.
        existing_keys.add(key)

    # Count how many transactions are successfully imported.
    imported_count = 0

    # Count how many transactions are skipped.
    skipped_count = 0

    # Process each transaction from the JSON file.
    for item in imported_data:

        # Handle invalid data and import errors.
        try:
            # Check whether the imported item has the expected structure.
            if not isinstance(item, (list, tuple)) or len(item) < 7:
                skipped_count += 1
                continue

            # Extract and convert the transaction information.
            transaction_type = str(item[1]).lower()
            amount = float(item[2])
            category = str(item[3])
            description = str(item[4])
            transaction_date = date.fromisoformat(str(item[5])[:10])
            currency = str(item[6])

            # Create a key for the imported transaction.
            key = (
                transaction_type,
                amount,
                category,
                description,
                str(transaction_date),
                currency
            )

            # Check whether this transaction already exists.
            if key in existing_keys:
                skipped_count += 1
                continue

            # Create a Transaction object using the imported details.
            transaction = Transaction(
                transaction_type,
                amount,
                category,
                description,
                transaction_date,
                currency
            )

            # Save the transaction in the database.
            finance.add_transaction(transaction)

            # Add the key to prevent duplicate imports in the same process.
            existing_keys.add(key)

            # Increase the successful import count.
            imported_count += 1

        # Handle invalid values or incomplete transaction data.
        except (ValueError, TypeError, IndexError) as error:
            print("A transaction could not be imported:", error)
            skipped_count += 1

    # Display the import results.
    print("\nJSON IMPORT SUMMARY")
    print("-------------------")
    print(f"Transactions imported: {imported_count}")
    print(f"Transactions skipped:  {skipped_count}")


# ---------------- CURRENCY CONVERTER ----------------

# This function converts an amount between two currencies.
def currency_converter():
    """Convert an amount between two currencies using an external API."""

    print("\nCURRENCY CONVERTER")
    print("------------------")

    # Try to get the amount and currency information from the user.
    try:
        # Ask for the amount to convert.
        amount = float(input("Enter amount to convert: "))

        # Check that the amount is positive.
        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        # Ask for the source currency.
        base_currency = input(
            "Enter source currency (e.g. EUR): "
        ).strip().upper()

        # Ask for the target currency.
        target_currency = input(
            "Enter target currency (e.g. INR): "
        ).strip().upper()

        # Check that both currency codes are provided.
        if not base_currency or not target_currency:
            print("Currency codes cannot be empty.")
            return

        # Convert the amount using the CurrencyService and external API.
        converted_amount = currency_service.convert_currency(
            amount,
            base_currency,
            target_currency
        )

        # Display the conversion result.
        print("\nCURRENCY CONVERSION RESULT")
        print("--------------------------")
        print(
            f"{amount:.2f} {base_currency} = "
            f"{converted_amount:.2f} {target_currency}"
        )

    # Handle invalid amount or currency values.
    except ValueError as error:
        print(f"Invalid input or currency: {error}")

    # Handle connection errors from the currency API.
    except ConnectionError as error:
        print(f"Currency API connection error: {error}")


# ---------------- MONTHLY SPENDING CHART ----------------

# This function displays expenses for each month of a selected year.
def show_monthly_spending_chart():
    """Display monthly expense trends using a bar chart."""

    print("\nMONTHLY SPENDING CHART")
    print("----------------------")

    # Try to get and validate the year.
    try:
        # Ask for a year or use the current year by default.
        year_input = input(
            f"Enter year or press Enter for {date.today().year}: "
        ).strip()

        # Convert the entered year into an integer.
        year = int(year_input) if year_input else date.today().year

        # Check whether the year is valid.
        if year < 1900:
            print("Please enter a valid year.")
            return

        # Retrieve all transactions from the database.
        transactions = finance.get_all_transactions()

        # Calculate monthly expenses for the selected year.
        monthly_spending = analytics.get_monthly_spending(
            transactions,
            year,
            currency="EUR"
        )

        # Display the monthly spending chart.
        chart_service.show_monthly_spending_chart(
            monthly_spending,
            year,
            currency="EUR"
        )

    # Handle an invalid year input.
    except ValueError:
        print("Please enter a valid year.")


# ---------------- CATEGORY SPENDING CHART ----------------

# This function displays expenses grouped by category.
def show_category_spending_chart():
    """Display expense distribution across categories."""

    print("\nCATEGORY-WISE SPENDING CHART")
    print("-----------------------------")

    # Retrieve all transactions from the database.
    transactions = finance.get_all_transactions()

    # Calculate the expenses for each category in EUR.
    category_spending = analytics.get_category_spending(
        transactions,
        currency="EUR"
    )

    # Display the category spending pie chart.
    chart_service.show_category_spending_chart(
        category_spending,
        currency="EUR"
    )


# ---------------- CONSOLE MENU ----------------

# This function contains the command-line menu for the application.
def main():
    """Run the Personal Finance Tracker application."""

    # Keep displaying the menu until the user chooses to exit.
    while True:

        # Display the main menu heading.
        print("\n" + "=" * 42)
        print("       PERSONAL FINANCE TRACKER")
        print("=" * 42)

        # Display the available menu options.
        print("1. Add Income or Expense")
        print("2. View Financial Summary")
        print("3. View Transaction History")
        print("4. Set or Update Monthly Budget")
        print("5. View Monthly Budgets")
        print("6. Export Transactions to JSON")
        print("7. Export Transactions to CSV")
        print("8. Import Transactions from JSON")
        print("9. Currency Converter")
        print("10. Monthly Spending Chart")
        print("11. Category-wise Spending Chart")
        print("12. Exit")

        # Ask the user to select an option.
        choice = input("\nEnter your choice (1-12): ").strip()

        # Call the appropriate function based on the user's choice.
        if choice == "1":
            add_new_transaction()

        elif choice == "2":
            display_summary()

        elif choice == "3":
            display_transactions()

        elif choice == "4":
            add_monthly_budget()

        elif choice == "5":
            display_monthly_budgets()

        elif choice == "6":
            export_transactions_json()

        elif choice == "7":
            export_transactions_csv()

        elif choice == "8":
            import_transactions_json()

        elif choice == "9":
            currency_converter()

        elif choice == "10":
            show_monthly_spending_chart()

        elif choice == "11":
            show_category_spending_chart()

        # Exit the menu when the user selects option 12.
        elif choice == "12":
            print("\nThank you for using Personal Finance Tracker!")
            break

        # Handle an invalid menu selection.
        else:
            print("Invalid choice. Please select a number between 1 and 12.")


# ---------------- START APPLICATION ----------------

# This condition checks whether this file is being run directly.
if __name__ == "__main__":

    # Create the GUI dashboard and pass the required services to it.
    app = FinanceDashboard(
        finance=finance,
        file_service=file_service,
        currency_service=currency_service,
        analytics=analytics,
        chart_service=chart_service
    )

    # Start the GUI application.
    app.run()
