
# Import Matplotlib to create charts and graphs.
import matplotlib.pyplot as plt


# This class contains methods for creating financial charts.
class ChartService:

    # This method creates a bar chart showing monthly expenses.
    def show_monthly_spending_chart(
        self, monthly_spending, year, currency="EUR"
    ):
        # Display a bar chart of monthly expenses.

        # Check whether monthly spending data is available.
        if not monthly_spending:

            # Print a message if there is no data to display.
            print("No monthly spending data available.")

            # Stop the method if no data is available.
            return

        # Store the names of all twelve months.
        months = [
            "January", "February", "March", "April",
            "May", "June", "July", "August",
            "September", "October", "November", "December"
        ]

        # Get the spending amount for each month.
        # If a month has no data, use zero as its spending amount.
        spending_values = [
            monthly_spending.get(month, 0)
            for month in months
        ]

        # Create a new figure with the specified width and height.
        plt.figure(figsize=(10, 5))

        # Create a bar chart using the months and spending values.
        plt.bar(months, spending_values)

        # Add a title to the chart with the selected year.
        plt.title(f"Monthly Spending - {year}")

        # Label the horizontal axis with the month information.
        plt.xlabel("Month")

        # Label the vertical axis with the expense amount and currency.
        plt.ylabel(f"Expenses ({currency})")

        # Rotate the month labels to make them easier to read.
        plt.xticks(rotation=45)

        # Add horizontal grid lines to make spending values easier to compare.
        plt.grid(axis="y", linestyle="--", alpha=0.5)

        # Adjust the layout so that labels and the chart fit properly.
        plt.tight_layout()

        # Display the monthly spending chart.
        plt.show()

    # This method creates a pie chart showing expenses by category.
    def show_category_spending_chart(
        self, category_spending, currency="EUR"
    ):
        # Display a pie chart of expenses by category.

        # Check whether category spending data is available.
        if not category_spending:

            # Print a message if no category data is available.
            print("No category spending data available.")

            # Stop the method if no data is available.
            return

        # Get the category names from the spending dictionary.
        categories = list(category_spending.keys())

        # Get the spending amounts for each category.
        amounts = list(category_spending.values())

        # Check whether the total spending amount is positive.
        if sum(amounts) <= 0:

            # Print a message if there are no positive spending values.
            print("No positive spending values available.")

            # Stop the method if the values cannot be used for the chart.
            return

        # Create a new figure with the specified width and height.
        plt.figure(figsize=(8, 6))

        # Create a pie chart using the category names and spending amounts.
        # Display category labels and percentages on the chart.
        plt.pie(
            amounts,
            labels=categories,
            autopct="%1.1f%%",
            startangle=90
        )

        # Add a title to the pie chart with the selected currency.
        plt.title(f"Spending by Category ({currency})")

        # Make the pie chart appear circular rather than oval-shaped.
        plt.axis("equal")

        # Adjust the layout so that the chart fits properly.
        plt.tight_layout()

        # Display the category spending chart.
        plt.show()
