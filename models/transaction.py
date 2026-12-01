
# Import date to work with dates in Python.
from datetime import date


# This class represents a single financial transaction.
class Transaction:

    # This method initializes a transaction with its details.
    def __init__(
        self,
        transaction_type,
        amount,
        category,
        description,
        transaction_date=None,
        currency="EUR"
    ):

        # Check whether the transaction type is income or expense.
        if transaction_type not in ["income", "expense"]:

            # Raise an error if the transaction type is invalid.
            raise ValueError("Transaction type must be income or expense.")

        # Check whether the transaction amount is greater than zero.
        if amount <= 0:

            # Raise an error if the amount is zero or negative.
            raise ValueError("Amount must be greater than zero.")

        # Store whether the transaction is income or expense.
        self.transaction_type = transaction_type

        # Store the transaction amount.
        self.amount = amount

        # Store the category of the transaction.
        self.category = category

        # Store the transaction description.
        self.description = description

        # Store the transaction date or use today's date if none is provided.
        self.transaction_date = transaction_date or date.today()

        # Store the currency used for the transaction.
        self.currency = currency

    # This method returns the transaction details as readable text.
    def __str__(self):

        # Combine the transaction details into a formatted string.
        return (
            f"{self.transaction_type}: {self.amount} {self.currency} | "
            f"{self.category} | {self.description} | "
            f"{self.transaction_date}"
        )
