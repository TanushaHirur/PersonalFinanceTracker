
import pytest
from datetime import date

# Import the database class used to store and retrieve data.
from database.database import Database

# Import the classes used to create transactions and budgets.
from models.transaction import Transaction
from models.budget import Budget


# This fixture creates a temporary database for testing.
# Each test gets its own database, so tests do not affect each other.
@pytest.fixture
def db(tmp_path):
    # Create a path for a temporary database file.
    database_path = tmp_path / "test_finance.db"

    # Create the database using the temporary file path.
    database = Database(str(database_path))

    # Create the required database tables.
    database.create_table()

    # Return the database so the tests can use it.
    return database


# This helper function creates a transaction for testing.
# Default values are provided so they can be reused in different tests.
def create_transaction(
    transaction_type="expense",
    amount=50.0,
    category="Food",
    description="Test transaction",
    transaction_date=date(2026, 11, 14),
    currency="EUR"
):
    # Create and return a Transaction object using the given values.
    return Transaction(
        transaction_type,
        amount,
        category,
        description,
        transaction_date,
        currency
    )


# Test whether a transaction can be added to and retrieved from the database.
def test_add_and_read_transaction(db):
    # Create a sample transaction.
    transaction = create_transaction()

    # Add the transaction to the database.
    result = db.add_transaction(transaction)

    # Check whether the transaction was successfully saved.
    assert result is True

    # Retrieve all transactions from the database.
    transactions = db.get_transactions()

    # Check that exactly one transaction was saved.
    assert len(transactions) == 1

    # Check that the saved transaction has the correct type.
    assert transactions[0][1] == "expense"

    # Check that the saved transaction has the correct amount.
    assert transactions[0][2] == 50.0

    # Check that the saved transaction has the correct category.
    assert transactions[0][3] == "Food"


# Test whether an existing transaction can be updated.
def test_update_transaction(db):
    # Create the original transaction.
    original = create_transaction()

    # Save the original transaction in the database.
    db.add_transaction(original)

    # Get the ID of the saved transaction.
    transaction_id = db.get_transactions()[0][0]

    # Create a new transaction with updated information.
    updated = create_transaction(
        transaction_type="income",
        amount=100.0,
        category="Salary",
        description="Monthly salary"
    )

    # Update the original transaction using its ID.
    result = db.update_transaction(transaction_id, updated)

    # Check whether the update was successful.
    assert result is True

    # Retrieve the transactions after the update.
    transactions = db.get_transactions()

    # Check that the transaction type was updated.
    assert transactions[0][1] == "income"

    # Check that the amount was updated.
    assert transactions[0][2] == 100.0

    # Check that the category was updated.
    assert transactions[0][3] == "Salary"


# Test whether a transaction can be deleted from the database.
def test_delete_transaction(db):
    # Create a sample transaction.
    transaction = create_transaction()

    # Save the transaction in the database.
    db.add_transaction(transaction)

    # Get the ID of the saved transaction.
    transaction_id = db.get_transactions()[0][0]

    # Delete the transaction using its ID.
    result = db.delete_transaction(transaction_id)

    # Check whether the transaction was successfully deleted.
    assert result is True

    # Check that no transactions remain in the database.
    assert db.get_transactions() == []


# Test whether deleting a transaction that does not exist is handled correctly.
def test_delete_non_existing_transaction(db):
    # Try to delete a transaction with an ID that does not exist.
    result = db.delete_transaction(999)

    # Check that the database returns False.
    assert result is False


# Test whether a monthly budget can be added and retrieved.
def test_add_and_read_budget(db):
    # Create a budget for the Food category.
    budget = Budget("Food", 300.0, 11, 2026)

    # Save the budget in the database.
    result = db.add_budget(budget)

    # Check whether the budget was successfully saved.
    assert result is True

    # Retrieve budgets for November 2026.
    budgets = db.get_budgets(11, 2026)

    # Check that exactly one budget was saved.
    assert len(budgets) == 1

    # Check that the saved budget has the correct category.
    assert budgets[0][1] == "Food"

    # Check that the saved budget has the correct monthly limit.
    assert budgets[0][2] == 300.0


# Test whether an existing monthly budget is updated.
def test_update_existing_budget(db):
    # Create the first budget for the Food category.
    first_budget = Budget("Food", 300.0, 11, 2026)

    # Save the first budget.
    db.add_budget(first_budget)

    # Create another budget for the same category, month and year.
    # This budget has a different monthly limit.
    updated_budget = Budget("Food", 500.0, 11, 2026)

    # Save the updated budget.
    db.add_budget(updated_budget)

    # Retrieve the budget for November 2026.
    budgets = db.get_budgets(11, 2026)

    # Check that only one budget exists for this category and period.
    assert len(budgets) == 1

    # Check that the monthly limit was updated to 500 euros.
    assert budgets[0][2] == 500.0


# Test whether category spending is calculated correctly.
def test_calculate_category_spending(db):
    # Add a 50 EUR expense for Food in November.
    db.add_transaction(
        create_transaction(
            amount=50.0,
            category="Food",
            transaction_date=date(2026, 11, 2)
        )
    )

    # Add another 25 EUR expense for Food in November.
    db.add_transaction(
        create_transaction(
            amount=25.0,
            category="Food",
            transaction_date=date(2026, 11, 10)
        )
    )

    # Add an income transaction.
    # Income should not be included in category expense calculations.
    db.add_transaction(
        create_transaction(
            transaction_type="income",
            amount=100.0,
            category="Food"
        )
    )

    # Add a Food expense in USD.
    # USD should not be included in the EUR spending calculation.
    db.add_transaction(
        create_transaction(
            amount=30.0,
            category="Food",
            currency="USD"
        )
    )

    # Add a Food expense from October.
    # Expenses from another month should not be included.
    db.add_transaction(
        create_transaction(
            amount=40.0,
            category="Food",
            transaction_date=date(2026, 10, 15)
        )
    )

    # Calculate Food expenses for November 2026.
    spending = db.get_category_spending("Food", 11, 2026)

    # Check that only the two November EUR expenses are included.
    # 50 EUR + 25 EUR = 75 EUR.
    assert spending == 75.0
