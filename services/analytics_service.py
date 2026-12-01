
# Import defaultdict to automatically create default values in dictionaries.
from collections import defaultdict

# Import datetime to work with and convert dates.
from datetime import datetime


# This class contains methods for analysing financial transactions.
class AnalyticsService:

    # This method gets a specific value from a transaction.
    # The transaction may be a database row, dictionary or object.
    def _get_value(self, transaction, field):
        # Get a transaction value from a database row, dictionary or object.

        # Store the positions of transaction fields in a database row.
        fields = {
            "transaction_type": 1,
            "amount": 2,
            "category": 3,
            "transaction_date": 5,
            "currency": 6
        }

        # Check whether the transaction is stored as a dictionary.
        if isinstance(transaction, dict):

            # Get the requested value using its field name.
            return transaction.get(field)

        # Check whether the transaction has the requested attribute.
        if hasattr(transaction, field):

            # Get the value of the requested attribute.
            return getattr(transaction, field)

        # If it is a database row, get the value using its position.
        return transaction[fields[field]]

    # This method converts a transaction date into a date object.
    def _parse_date(self, date_value):
        # Convert a transaction date into a date object.

        # Check whether the value already has a year attribute.
        if hasattr(date_value, "year"):

            # Return the date value without converting it.
            return date_value

        # Convert the date string into a Python date object.
        # Only the first ten characters are used to get the date.
        return datetime.fromisoformat(str(date_value)[:10]).date()

    # This method calculates expenses for each category.
    def get_category_spending(self, transactions, currency="EUR"):
        # Calculate expenses for each category.

        # Create a dictionary to store spending totals for categories.
        # defaultdict(float) starts each new category with zero.
        category_totals = defaultdict(float)

        # Go through each transaction in the list.
        for transaction in transactions:

            # Get the transaction type and convert it to lowercase.
            transaction_type = str(
                self._get_value(transaction, "transaction_type")
            ).lower()

            # Get the transaction currency and convert it to uppercase.
            transaction_currency = str(
                self._get_value(transaction, "currency")
            ).upper()

            # Check whether the transaction is an expense
            # and whether it uses the selected currency.
            if (
                transaction_type == "expense"
                and transaction_currency == currency.upper()
            ):

                # Get the category, remove extra spaces
                # and capitalize the category name properly.
                category = str(
                    self._get_value(transaction, "category")
                ).strip().title()

                # Get the transaction amount and convert it to a float.
                amount = float(
                    self._get_value(transaction, "amount")
                )

                # Add the amount to the spending total for this category.
                category_totals[category] += amount

        # Convert the dictionary into a regular dictionary and return it.
        return dict(category_totals)

    # This method calculates total expenses for each month of a year.
    def get_monthly_spending(self, transactions, year, currency="EUR"):
        # Calculate total expenses for each month.

        # Create a dictionary to store monthly spending totals.
        monthly_totals = defaultdict(float)

        # Go through each transaction in the list.
        for transaction in transactions:

            # Get the transaction type and convert it to lowercase.
            transaction_type = str(
                self._get_value(transaction, "transaction_type")
            ).lower()

            # Get the transaction currency and convert it to uppercase.
            transaction_currency = str(
                self._get_value(transaction, "currency")
            ).upper()

            # Check whether the transaction is an expense
            # and whether it uses the selected currency.
            if (
                transaction_type == "expense"
                and transaction_currency == currency.upper()
            ):

                # Get the transaction date and convert it into a date object.
                transaction_date = self._parse_date(
                    self._get_value(transaction, "transaction_date")
                )

                # Check whether the transaction belongs to the selected year.
                if transaction_date.year == year:

                    # Get the month name from the transaction date.
                    month = transaction_date.strftime("%B")

                    # Get the transaction amount and convert it to a float.
                    amount = float(
                        self._get_value(transaction, "amount")
                    )

                    # Add the amount to the spending total for that month.
                    monthly_totals[month] += amount

        # Convert the dictionary into a regular dictionary and return it.
        return dict(monthly_totals)

    # This method calculates the total expenses in a selected currency.
    def get_total_expenses(self, transactions, currency="EUR"):
        # Calculate total expenses in the selected currency.

        # Start the total expenses amount at zero.
        total = 0.0

        # Go through each transaction in the list.
        for transaction in transactions:

            # Get the transaction type and convert it to lowercase.
            transaction_type = str(
                self._get_value(transaction, "transaction_type")
            ).lower()

            # Get the transaction currency and convert it to uppercase.
            transaction_currency = str(
                self._get_value(transaction, "currency")
            ).upper()

            # Check whether the transaction is an expense
            # and whether it uses the selected currency.
            if (
                transaction_type == "expense"
                and transaction_currency == currency.upper()
            ):

                # Add the transaction amount to the total expenses.
                total += float(
                    self._get_value(transaction, "amount")
                )

        # Round the total to two decimal places and return it.
        return round(total, 2)

    # This method finds the category with the highest spending.
    def get_top_spending_category(self, transactions, currency="EUR"):
        # Find the category with the highest expenses.

        # Get the spending totals for all categories.
        category_totals = self.get_category_spending(
            transactions, currency
        )

        # Check whether category spending information is available.
        if not category_totals:

            # Return None if there is no category spending data.
            return None

        # Find and return the category with the highest spending amount.
        return max(category_totals, key=category_totals.get)

    # This method calculates average monthly spending for a selected year.
    def get_average_monthly_spending(
        self, transactions, year, currency="EUR"
    ):
        # Calculate average monthly expenses for the selected year.

        # Get the spending totals for each month of the selected year.
        monthly_totals = self.get_monthly_spending(
            transactions, year, currency
        )

        # Check whether monthly spending data is available.
        if not monthly_totals:

            # Return zero if there is no monthly spending data.
            return 0.0

        # Calculate the average using the available monthly totals.
        average = sum(monthly_totals.values()) / len(monthly_totals)

        # Round the average to two decimal places and return it.
        return round(average, 2)
