
# This class represents a monthly budget for a specific expense category.
class Budget:
    # This method initializes the budget object with its details.
    def __init__(self, category, monthly_limit, month, year):

        # Store the expense category for this budget.
        self.category = category

        # Convert the monthly budget limit into a float number.
        self.monthly_limit = float(monthly_limit)

        # Convert the month into an integer and store it.
        self.month = int(month)

        # Convert the year into an integer and store it.
        self.year = int(year)

    # This method calculates how much money is left in the budget.
    def calculate_remaining(self, total_spent):

        # Subtract the amount spent from the monthly budget limit.
        return self.monthly_limit - total_spent

    # This method calculates the percentage of the budget already used.
    def calculate_usage_percentage(self, total_spent):

        # Check whether the monthly budget limit is zero or negative.
        if self.monthly_limit <= 0:

            # Return zero to avoid division by zero.
            return 0

        # Calculate the percentage of the budget that has been spent.
        return (total_spent / self.monthly_limit) * 100

    # This method checks the current spending against the budget limit.
    def check_budget_status(self, total_spent):

        # Check whether the spending is greater than the budget limit.
        if total_spent > self.monthly_limit:

            # Return a message if the budget has been exceeded.
            return "Over Budget"

        # Check whether the entire budget amount has been spent.
        elif total_spent == self.monthly_limit:

            # Return a message if the budget is fully used.
            return "Budget Fully Used"

        # Return this message if spending is below the budget limit.
        return "Within Budget"

    # This method returns the budget details as a readable string.
    def __str__(self):

        # Combine the budget details into a formatted text.
        return (
            f"Category: {self.category}\n"
            f"Monthly Limit: EUR {self.monthly_limit:.2f}\n"
            f"Month: {self.month}/{self.year}"
        )
