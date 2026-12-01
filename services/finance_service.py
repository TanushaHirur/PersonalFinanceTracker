class FinanceService:
    """Handle financial transactions and budget calculations."""

    # Initialize the FinanceService with the database.
    def __init__(self, database):
        self.database = database

    # ---------------- TRANSACTIONS ----------------

    # This method saves a new transaction in the database.
    def add_transaction(self, transaction):
        """Save a transaction in the database."""
        return self.database.add_transaction(transaction)

    # This method retrieves all saved transactions.
    def get_all_transactions(self):
        """Retrieve all saved transactions."""
        return self.database.get_transactions()

    # This method updates an existing transaction using its ID.
    def update_transaction(self, transaction_id, transaction):
        """Update an existing transaction."""
        return self.database.update_transaction(
            transaction_id,
            transaction
        )

    # This method deletes a transaction using its ID.
    def delete_transaction(self, transaction_id):
        """Delete a transaction using its ID."""
        return self.database.delete_transaction(transaction_id)

    # This method calculates the total income from all transactions.
    def calculate_total_income(self):
        """Calculate total income."""
        transactions = self.get_all_transactions()

        # Add the amounts of transactions that are marked as income.
        return sum(
            item[2]
            for item in transactions
            if item[1] == "income"
        )

    # This method calculates the total expenses from all transactions.
    def calculate_total_expenses(self):
        """Calculate total expenses."""
        transactions = self.get_all_transactions()

        # Add the amounts of transactions that are marked as expenses.
        return sum(
            item[2]
            for item in transactions
            if item[1] == "expense"
        )

    # This method calculates the remaining balance.
    def calculate_balance(self):
        """Calculate remaining balance."""

        # Subtract total expenses from total income.
        return (
            self.calculate_total_income()
            - self.calculate_total_expenses()
        )

    # This method returns income, expenses and balance together.
    def get_financial_summary(self):
        """Return the financial summary."""

        # Store the financial summary in a dictionary.
        return {
            "total_income": self.calculate_total_income(),
            "total_expenses": self.calculate_total_expenses(),
            "balance": self.calculate_balance()
        }

    # ---------------- BUDGETS ----------------

    # This method saves a new monthly budget in the database.
    def add_budget(self, budget):
        """Save a monthly budget."""
        return self.database.add_budget(budget)

    # This method retrieves budgets for a selected month and year.
    def get_monthly_budgets(self, month, year):
        """Retrieve budgets for a selected month."""
        return self.database.get_budgets(month, year)

    # This method checks the spending and remaining amount for a budget.
    def get_budget_status(self, budget):
        """Calculate spending and remaining budget."""

        # Get the total spending for the budget's category, month and year.
        total_spent = self.database.get_category_spending(
            budget.category,
            budget.month,
            budget.year
        )

        # Return the spending details and budget status.
        return {
            "total_spent": total_spent,

            # Calculate how much money is still available.
            "remaining": budget.calculate_remaining(total_spent),

            # Calculate the percentage of the budget already used.
            "usage_percentage": budget.calculate_usage_percentage(total_spent),

            # Check whether the spending is within or above the budget.
            "status": budget.check_budget_status(total_spent)
        }