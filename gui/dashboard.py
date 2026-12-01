# Import CustomTkinter to create the graphical user interface
import customtkinter as ctk

# Import messagebox to display messages and error popups
from tkinter import messagebox

# Import date to work with transaction dates and today's date
from datetime import date

# Import the Transaction class to create transaction objects
from models.transaction import Transaction

# Import the Budget class to create budget objects
from models.budget import Budget


# This class creates and manages the main application window
class FinanceDashboard:

    # This constructor receives the services needed by the dashboard
    def __init__(
        self,
        finance,
        file_service,
        currency_service,
        analytics,
        chart_service
    ):
        # Store the finance service to manage transactions and budgets
        self.finance = finance

        # Store the file service for importing and exporting data
        self.file_service = file_service

        # Store the currency service for currency conversion
        self.currency_service = currency_service

        # Store the analytics service for analysing financial data
        self.analytics = analytics

        # Store the chart service for displaying charts
        self.chart_service = chart_service

        # Set the appearance of the application based on the system settings
        ctk.set_appearance_mode("System")

        # Set the default colour theme of the application
        ctk.set_default_color_theme("blue")

        # Create the main application window
        self.root = ctk.CTk()

        # Set the title displayed at the top of the window
        self.root.title("Personal Finance Tracker")

        # Set the initial width and height of the application window
        self.root.geometry("1100x750")

        # Set the minimum size allowed for the application window
        self.root.minsize(900, 650)

        # Call the method that builds all the tabs and interface elements
        self.build_interface()

        # Refresh the dashboard to display the latest financial information
        self.refresh_all()

    # ---------------- MAIN INTERFACE ----------------

    # This method creates the main interface of the application
    def build_interface(self):

        # Create the main heading of the application
        heading = ctk.CTkLabel(
            self.root,
            text="PERSONAL FINANCE TRACKER",
            font=("Arial", 26, "bold")
        )

        # Display the heading with some space around it
        heading.pack(pady=(20, 5))

        # Create a subtitle explaining the purpose of the application
        subtitle = ctk.CTkLabel(
            self.root,
            text="Manage your income, expenses and monthly budgets",
            font=("Arial", 14)
        )

        # Display the subtitle below the main heading
        subtitle.pack(pady=(0, 15))

        # Create a tab view to organise the different features
        self.tabs = ctk.CTkTabview(self.root)

        # Display the tab view and allow it to expand inside the window
        self.tabs.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        # Create the Overview tab
        self.tabs.add("Overview")

        # Create the Transactions tab
        self.tabs.add("Transactions")

        # Create the Budgets tab
        self.tabs.add("Budgets")

        # Create the Analytics tab
        self.tabs.add("Analytics")

        # Create the Currency tab
        self.tabs.add("Currency")

        # Create the Data tab
        self.tabs.add("Data")

        # Call the method to build the Overview tab
        self.build_overview_tab()

        # Call the method to build the Transactions tab
        self.build_transactions_tab()

        # Call the method to build the Budgets tab
        self.build_budgets_tab()

        # Call the method to build the Analytics tab
        self.build_analytics_tab()

        # Call the method to build the Currency tab
        self.build_currency_tab()

        # Call the method to build the Data tab
        self.build_data_tab()

    # ---------------- OVERVIEW ----------------

    # This method creates the Overview tab
    def build_overview_tab(self):

        # Get the Overview tab so we can add widgets to it
        tab = self.tabs.tab("Overview")

        # Create the title for the financial overview
        title = ctk.CTkLabel(
            tab,
            text="Financial Overview",
            font=("Arial", 22, "bold")
        )

        # Display the title inside the Overview tab
        title.pack(pady=20)

        # Create a frame to hold the three financial summary cards
        cards = ctk.CTkFrame(tab)

        # Display the frame across the available width
        cards.pack(fill="x", padx=20, pady=10)

        # Give all three columns equal space inside the frame
        cards.grid_columnconfigure((0, 1, 2), weight=1)

        # Create the card that displays total income
        self.income_label = self.create_stat_card(
            cards, "Total Income", 0
        )

        # Create the card that displays total expenses
        self.expense_label = self.create_stat_card(
            cards, "Total Expenses", 1
        )

        # Create the card that displays the remaining balance
        self.balance_label = self.create_stat_card(
            cards, "Balance", 2
        )

        # Create a message to display below the financial summary
        self.overview_message = ctk.CTkLabel(
            tab,
            text="Your financial summary will appear here.",
            font=("Arial", 15)
        )

        # Display the message inside the Overview tab
        self.overview_message.pack(pady=30)

        # Create a button to refresh the financial information
        refresh_button = ctk.CTkButton(
            tab,
            text="Refresh Overview",
            command=self.refresh_all
        )

        # Display the refresh button
        # Clicking it calls the refresh_all method
        refresh_button.pack(pady=10)

    # This method creates a single financial summary card
    def create_stat_card(self, parent, title, column):

        # Create a frame to hold the card information
        card = ctk.CTkFrame(parent, corner_radius=12)

        # Place the card in the selected column
        card.grid(
            row=0,
            column=column,
            padx=10,
            pady=15,
            sticky="nsew"
        )

        # Create a label to display the card title
        title_label = ctk.CTkLabel(
            card,
            text=title,
            font=("Arial", 15)
        )

        # Display the title inside the card
        title_label.pack(pady=(20, 10))

        # Create a label to display the financial amount
        # It initially displays zero
        value_label = ctk.CTkLabel(
            card,
            text="EUR 0.00",
            font=("Arial", 22, "bold")
        )

        # Display the financial amount below the card title
        value_label.pack(pady=(5, 20))

        # Return the value label so it can be updated later
        return value_label

    # This method updates the financial summary on the Overview tab
    def refresh_overview(self):

        # Get the total income, expenses and balance from the finance service
        summary = self.finance.get_financial_summary()

        # Update the income card with the total income
        self.income_label.configure(
            text=f"EUR {summary['total_income']:.2f}"
        )

        # Update the expense card with the total expenses
        self.expense_label.configure(
            text=f"EUR {summary['total_expenses']:.2f}"
        )

        # Update the balance card with the current balance
        self.balance_label.configure(
            text=f"EUR {summary['balance']:.2f}"
        )

        # Update the message to show that the information is up to date
        self.overview_message.configure(
            text="Your financial information is up to date."
        )

    # ---------------- TRANSACTIONS ----------------

    # This method creates the Transactions tab
    def build_transactions_tab(self):

        # Get the Transactions tab so we can add widgets to it
        tab = self.tabs.tab("Transactions")

        # Create the heading for adding a new transaction
        title = ctk.CTkLabel(
            tab,
            text="Add New Transaction",
            font=("Arial", 20, "bold")
        )

        # Display the heading
        title.pack(pady=10)

        # Create a frame to hold the transaction input fields
        form = ctk.CTkFrame(tab)

        # Display the form across the available width
        form.pack(fill="x", padx=20, pady=10)

        # Create a dropdown menu to select income or expense
        self.type_menu = ctk.CTkOptionMenu(
            form,
            values=["Expense", "Income"]
        )

        # Display the dropdown menu
        self.type_menu.pack(fill="x", padx=15, pady=8)

        # Create an input field to enter the transaction amount
        self.amount_entry = ctk.CTkEntry(
            form,
            placeholder_text="Amount in EUR"
        )

        # Display the amount input field
        self.amount_entry.pack(fill="x", padx=15, pady=8)

        # Create an input field to enter the transaction category
        self.category_entry = ctk.CTkEntry(
            form,
            placeholder_text="Category (Food, Rent, Salary...)"
        )

        # Display the category input field
        self.category_entry.pack(fill="x", padx=15, pady=8)

        # Create an input field to enter the transaction description
        self.description_entry = ctk.CTkEntry(
            form,
            placeholder_text="Description"
        )

        # Display the description input field
        self.description_entry.pack(fill="x", padx=15, pady=8)

        # Create an input field to enter the transaction date
        self.transaction_date_entry = ctk.CTkEntry(
            form,
            placeholder_text="Date (YYYY-MM-DD)"
        )

        # Automatically fill the date field with today's date
        self.transaction_date_entry.insert(0, str(date.today()))

        # Display the date input field
        self.transaction_date_entry.pack(
            fill="x", padx=15, pady=8
        )

        # Create a button to add the transaction
        # Clicking it calls the add_transaction method
        add_button = ctk.CTkButton(
            form,
            text="Add Transaction",
            command=self.add_transaction
        )

        # Display the Add Transaction button
        add_button.pack(pady=15)

        # Create a heading for the transaction history
        history_title = ctk.CTkLabel(
            tab,
            text="Transaction History",
            font=("Arial", 18, "bold")
        )

        # Display the transaction history heading
        history_title.pack(pady=(15, 5))

        # Create a scrollable frame to display transaction records
        self.transaction_list = ctk.CTkScrollableFrame(
            tab,
            height=200
        )

        # Display the scrollable transaction list
        self.transaction_list.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    # This method takes the entered information and adds a transaction
    def add_transaction(self):

        # Get the selected transaction type and convert it to lowercase
        transaction_type = self.type_menu.get().lower()

        # Use try to check the entered values and handle possible errors
        try:
            # Convert the entered amount from text into a number
            amount = float(self.amount_entry.get())

            # Check if the amount is greater than zero
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            # Get the category and remove extra spaces from the beginning and end
            category = self.category_entry.get().strip()

            # Get the description and remove extra spaces from the beginning and end
            description = self.description_entry.get().strip()

            # Check whether category or description is empty
            if not category or not description:

                # Display an error message if any required field is empty
                messagebox.showerror(
                    "Invalid Input",
                    "Please enter both category and description."
                )

                # Stop the method if the required information is missing
                return

            # Convert the entered date into a date object
            # The date must follow the YYYY-MM-DD format
            transaction_date = date.fromisoformat(
                self.transaction_date_entry.get().strip()
            )

            # Create a Transaction object using the entered information
            transaction = Transaction(
                transaction_type,
                amount,
                category,
                description,
                transaction_date,
                "EUR"
            )

            # Send the transaction to the finance service to save it
            self.finance.add_transaction(transaction)

            # Display a success message after adding the transaction
            messagebox.showinfo(
                "Success",
                "Transaction added successfully!"
            )

            # Clear the amount input field after saving
            self.amount_entry.delete(0, "end")

            # Clear the category input field after saving
            self.category_entry.delete(0, "end")

            # Clear the description input field after saving
            self.description_entry.delete(0, "end")

            # Clear the date input field
            self.transaction_date_entry.delete(0, "end")

            # Set the date field back to today's date
            self.transaction_date_entry.insert(0, str(date.today()))

            # Refresh the overview and transaction history
            self.refresh_all()

        # Handle errors related to the entered amount or date
        except ValueError as error:

            # Display a message explaining that the entered values are invalid
            messagebox.showerror(
                "Invalid Input",
                f"Please check your amount and date.\n{error}"
            )

        # Handle any other unexpected errors
        except Exception as error:

            # Display the error message to the user
            messagebox.showerror(
                "Error",
                f"Unable to add transaction:\n{error}"
            )
                # ---------------- DISPLAY TRANSACTIONS ----------------

    # This method refreshes and displays the transaction history
    def refresh_transactions(self):

        # Remove all the existing widgets from the transaction list
        # This allows the list to be displayed again with updated information
        for widget in self.transaction_list.winfo_children():
            widget.destroy()

        # Get all transactions from the finance service
        transactions = self.finance.get_all_transactions()

        # Check if there are any transactions available
        if not transactions:

            # Display a message if no transactions have been recorded
            ctk.CTkLabel(
                self.transaction_list,
                text="No transactions recorded yet."
            ).pack(pady=15)

            # Stop the method if there are no transactions
            return

        # Loop through the transactions in reverse order
        # This helps display the most recent records first
        for transaction in reversed(transactions):

            # Unpack the transaction values into separate variables
            (
                transaction_id,
                transaction_type,
                amount,
                category,
                description,
                transaction_date,
                currency
            ) = transaction

            # Create a frame to hold the details of one transaction
            row = ctk.CTkFrame(self.transaction_list)

            # Display the transaction frame
            row.pack(fill="x", padx=5, pady=5)

            # Create a string containing all the transaction details
            # float(amount) converts the amount into a number
            # :.2f displays the amount with two decimal places
            details = (
                f"#{transaction_id}  |  {transaction_type.title()}  |  "
                f"{category}  |  {description}  |  "
                f"{transaction_date}  |  "
                f"{currency} {float(amount):.2f}"
            )

            # Create a label to display the transaction details
            ctk.CTkLabel(
                row,
                text=details,
                anchor="w"
            ).pack(
                side="left",
                fill="x",
                expand=True,
                padx=12,
                pady=10
            )

            # Create a frame to hold the Edit and Delete buttons
            actions = ctk.CTkFrame(
                row,
                fg_color="transparent"
            )

            # Display the buttons frame on the right side of the row
            actions.pack(side="right", padx=8, pady=5)

            # Create the Edit button for the selected transaction
            ctk.CTkButton(
                actions,
                text="Edit",
                width=65,

                # lambda allows the selected transaction to be passed
                # to the edit_transaction method when the button is clicked
                command=lambda item=transaction: self.edit_transaction(item)
            ).pack(side="left", padx=4)

            # Create the Delete button for the selected transaction
            ctk.CTkButton(
                actions,
                text="Delete",
                width=65,

                # Set the button colour to red
                fg_color="#B22222",
                hover_color="#8B0000",

                # Pass the selected transaction ID to the delete method
                command=lambda item_id=transaction_id: self.delete_transaction(item_id)
            ).pack(side="left", padx=4)

    # ---------------- EDIT TRANSACTION ----------------

    # This method opens a window to edit an existing transaction
    def edit_transaction(self, transaction):

        # Unpack the selected transaction into separate variables
        (
            transaction_id,
            transaction_type,
            amount,
            category,
            description,
            transaction_date,
            currency
        ) = transaction

        # Create a new window for editing the transaction
        edit_window = ctk.CTkToplevel(self.root)

        # Set the title of the edit window
        edit_window.title("Edit Transaction")

        # Set the initial size of the edit window
        edit_window.geometry("480x620")

        # Set the minimum size of the edit window
        edit_window.minsize(450, 580)

        # Keep the edit window connected to the main application window
        edit_window.transient(self.root)

        # Prevent the user from interacting with the main window
        # until the edit window is closed
        edit_window.grab_set()

        # Create a heading showing which transaction is being edited
        title = ctk.CTkLabel(
            edit_window,
            text=f"Edit Transaction #{transaction_id}",
            font=("Arial", 20, "bold")
        )

        # Display the heading
        title.pack(pady=15)

        # Create a frame to hold all the editing input fields
        form = ctk.CTkFrame(edit_window)

        # Display the form inside the edit window
        form.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(5, 0)
        )

        # Create a label for the transaction type
        ctk.CTkLabel(form, text="Transaction Type").pack(
            anchor="w", padx=15, pady=(10, 4)
        )

        # Create a dropdown menu to select Income or Expense
        type_menu = ctk.CTkOptionMenu(
            form,
            values=["Expense", "Income"]
        )

        # Set the dropdown to the transaction's existing type
        type_menu.set(transaction_type.title())

        # Display the transaction type dropdown
        type_menu.pack(fill="x", padx=15, pady=5)

        # Create a label for the amount field
        ctk.CTkLabel(form, text="Amount").pack(
            anchor="w", padx=15, pady=(8, 4)
        )

        # Create the input field for the amount
        amount_entry = ctk.CTkEntry(form)

        # Fill the input field with the existing amount
        amount_entry.insert(0, str(amount))

        # Display the amount input field
        amount_entry.pack(fill="x", padx=15, pady=5)

        # Create a label for the category field
        ctk.CTkLabel(form, text="Category").pack(
            anchor="w", padx=15, pady=(8, 4)
        )

        # Create the category input field
        category_entry = ctk.CTkEntry(form)

        # Fill the input field with the existing category
        category_entry.insert(0, category)

        # Display the category input field
        category_entry.pack(fill="x", padx=15, pady=5)

        # Create a label for the description field
        ctk.CTkLabel(form, text="Description").pack(
            anchor="w", padx=15, pady=(8, 4)
        )

        # Create the description input field
        description_entry = ctk.CTkEntry(form)

        # Fill the input field with the existing description
        # If the description is None, use an empty string instead
        description_entry.insert(0, description or "")

        # Display the description input field
        description_entry.pack(fill="x", padx=15, pady=5)

        # Create a label for the date field
        ctk.CTkLabel(form, text="Date (YYYY-MM-DD)").pack(
            anchor="w", padx=15, pady=(8, 4)
        )

        # Create the date input field
        date_entry = ctk.CTkEntry(form)

        # Fill the field with the existing date
        # [:10] takes the first ten characters of the date
        date_entry.insert(0, str(transaction_date)[:10])

        # Display the date input field
        date_entry.pack(fill="x", padx=15, pady=5)

        # This inner function saves the changes made to the transaction
        def save_changes():

            # Use try to check the new values and handle possible errors
            try:
                # Get the selected type and convert it to lowercase
                new_type = type_menu.get().lower()

                # Convert the entered amount into a number
                new_amount = float(amount_entry.get())

                # Get the new category and remove extra spaces
                new_category = category_entry.get().strip()

                # Get the new description and remove extra spaces
                new_description = description_entry.get().strip()

                # Convert the entered date into a date object
                new_date = date.fromisoformat(
                    date_entry.get().strip()
                )

                # Check whether the new amount is greater than zero
                if new_amount <= 0:
                    raise ValueError(
                        "Amount must be greater than zero."
                    )

                # Check whether the category or description is empty
                if not new_category or not new_description:
                    raise ValueError(
                        "Please enter both category and description."
                    )

                # Create a new Transaction object using the updated values
                updated_transaction = Transaction(
                    new_type,
                    new_amount,
                    new_category,
                    new_description,
                    new_date,
                    currency
                )

                # Send the transaction ID and updated details to the finance service
                # The finance service handles updating the database
                success = self.finance.update_transaction(
                    transaction_id,
                    updated_transaction
                )

                # Check if the transaction was successfully updated
                if success:

                    # Display a success message
                    messagebox.showinfo(
                        "Success",
                        "Transaction updated successfully!"
                    )

                    # Close the edit window after a successful update
                    edit_window.destroy()

                    # Refresh the overview and transaction history
                    self.refresh_all()

                else:

                    # Display an error message if the update failed
                    messagebox.showerror(
                        "Update Failed",
                        "The transaction could not be updated."
                    )

            # Handle errors related to the entered values
            except ValueError as error:

                # Display the validation error message
                messagebox.showerror(
                    "Invalid Input",
                    str(error)
                )

            # Handle any other unexpected errors
            except Exception as error:

                # Display the error message
                messagebox.showerror(
                    "Error",
                    f"Unable to update transaction:\n{error}"
                )

        # Create a frame to hold the Update and Cancel buttons
        button_frame = ctk.CTkFrame(
            edit_window,
            fg_color="transparent"
        )

        # Display the buttons frame at the bottom of the edit window
        button_frame.pack(
            fill="x",
            padx=20,
            pady=15
        )

        # Create the Update Transaction button
        update_button = ctk.CTkButton(
            button_frame,
            text="Update Transaction",
            height=40,

            # Call save_changes when the button is clicked
            command=save_changes
        )

        # Display the Update Transaction button
        update_button.pack(
            fill="x",
            padx=10,
            pady=5
        )

        # Create the Cancel button
        cancel_button = ctk.CTkButton(
            button_frame,
            text="Cancel",
            height=35,

            # Set the button colour to grey
            fg_color="gray",

            # Close the edit window without saving changes
            command=edit_window.destroy
        )

        # Display the Cancel button
        cancel_button.pack(
            fill="x",
            padx=10,
            pady=5
        )

    # ---------------- DELETE TRANSACTION ----------------

    # This method deletes a selected transaction
    def delete_transaction(self, transaction_id):

        # Ask the user to confirm before deleting the transaction
        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete transaction #{transaction_id}?"
        )

        # If the user selects No, stop the deletion process
        if not confirm:
            return

        # Use try to handle possible errors during deletion
        try:

            # Send the transaction ID to the finance service for deletion
            success = self.finance.delete_transaction(transaction_id)

            # Check whether the transaction was successfully deleted
            if success:

                # Display a success message
                messagebox.showinfo(
                    "Success",
                    "Transaction deleted successfully!"
                )

                # Refresh the overview and transaction history
                self.refresh_all()

            else:

                # Display an error message if the deletion failed
                messagebox.showerror(
                    "Delete Failed",
                    "The transaction could not be deleted."
                )

        # Handle any unexpected errors during deletion
        except Exception as error:

            # Display the error message
            messagebox.showerror(
                "Error",
                f"Unable to delete transaction:\n{error}"
            )

    # ---------------- MONTHLY BUDGETS ----------------

    # This method creates the Budgets tab
    def build_budgets_tab(self):

        # Get the Budgets tab so we can add widgets to it
        tab = self.tabs.tab("Budgets")

        # Create the heading for monthly budget management
        title = ctk.CTkLabel(
            tab,
            text="Monthly Budget Management",
            font=("Arial", 20, "bold")
        )

        # Display the heading
        title.pack(pady=15)

        # Create a frame to hold the budget input fields
        form = ctk.CTkFrame(tab)

        # Display the budget form
        form.pack(fill="x", padx=20, pady=10)
                # Create the input field for the budget category
        self.budget_category_entry = ctk.CTkEntry(
            form,
            placeholder_text="Category"
        )

        # Display the category input field
        self.budget_category_entry.pack(
            fill="x", padx=15, pady=8
        )

        # Create the input field for the monthly budget limit
        self.budget_limit_entry = ctk.CTkEntry(
            form,
            placeholder_text="Monthly limit in EUR"
        )

        # Display the budget limit input field
        self.budget_limit_entry.pack(
            fill="x", padx=15, pady=8
        )

        # Get today's date to use the current month and year as defaults
        current_date = date.today()

        # Create the input field for the budget month
        self.budget_month_entry = ctk.CTkEntry(
            form,
            placeholder_text="Month (1-12)"
        )

        # Automatically fill the month field with the current month
        self.budget_month_entry.insert(0, str(current_date.month))

        # Display the month input field
        self.budget_month_entry.pack(
            fill="x", padx=15, pady=8
        )

        # Create the input field for the budget year
        self.budget_year_entry = ctk.CTkEntry(
            form,
            placeholder_text="Year"
        )

        # Automatically fill the year field with the current year
        self.budget_year_entry.insert(0, str(current_date.year))

        # Display the year input field
        self.budget_year_entry.pack(
            fill="x", padx=15, pady=8
        )

        # Create a button to save or update the budget
        save_button = ctk.CTkButton(
            form,
            text="Save / Update Budget",
            command=self.save_budget
        )

        # Display the save budget button
        save_button.pack(pady=12)

        # Create a button to display the budgets for the selected month
        view_button = ctk.CTkButton(
            tab,
            text="View Monthly Budgets",
            command=self.refresh_budgets
        )

        # Display the view budgets button
        view_button.pack(pady=10)

        # Create a scrollable frame to display the budget records
        self.budget_list = ctk.CTkScrollableFrame(
            tab,
            height=220
        )

        # Display the scrollable budget list
        self.budget_list.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    # This method saves a new budget or updates an existing budget
    def save_budget(self):

        # Use try to validate the entered budget information
        try:
            # Get the category and remove extra spaces
            category = self.budget_category_entry.get().strip()

            # Convert the monthly budget limit into a number
            monthly_limit = float(self.budget_limit_entry.get())

            # Convert the entered month into an integer
            month = int(self.budget_month_entry.get())

            # Convert the entered year into an integer
            year = int(self.budget_year_entry.get())

            # Check whether the category is empty
            if not category:
                raise ValueError("Please enter a category.")

            # Check whether the budget limit is greater than zero
            if monthly_limit <= 0:
                raise ValueError("Budget must be greater than zero.")

            # Check whether the month is between 1 and 12
            if month < 1 or month > 12:
                raise ValueError("Month must be between 1 and 12.")

            # Check whether the year is valid
            if year < 1900:
                raise ValueError("Please enter a valid year.")

            # Create a Budget object using the entered details
            budget = Budget(
                category,
                monthly_limit,
                month,
                year
            )

            # Send the budget to the finance service to save it
            self.finance.add_budget(budget)

            # Display a success message
            messagebox.showinfo(
                "Success",
                "Monthly budget saved successfully!"
            )

            # Clear the category input field after saving
            self.budget_category_entry.delete(0, "end")

            # Clear the budget limit input field after saving
            self.budget_limit_entry.delete(0, "end")

            # Refresh the budget list to display the latest information
            self.refresh_budgets()

        # Handle errors related to the entered values
        except ValueError as error:

            # Display the validation error message
            messagebox.showerror("Invalid Input", str(error))

        # Handle any other unexpected errors
        except Exception as error:

            # Display the error message
            messagebox.showerror("Error", str(error))

    # This method displays budgets for the selected month and year
    def refresh_budgets(self):

        # Remove all existing widgets from the budget list
        # This allows the list to be updated with the latest records
        for widget in self.budget_list.winfo_children():
            widget.destroy()

        # Use try to check the selected month and year
        try:
            # Convert the entered month into an integer
            month = int(self.budget_month_entry.get())

            # Convert the entered year into an integer
            year = int(self.budget_year_entry.get())

            # Check whether the month and year are valid
            if month < 1 or month > 12 or year < 1900:
                raise ValueError(
                    "Please enter a valid month and year."
                )

            # Get the budgets for the selected month and year
            budgets = self.finance.get_monthly_budgets(month, year)

            # Check whether any budgets were found
            if not budgets:

                # Display a message if no budgets are available
                ctk.CTkLabel(
                    self.budget_list,
                    text="No budgets found for this month."
                ).pack(pady=15)

                # Stop the method if no budgets were found
                return

            # Loop through each budget record
            for record in budgets:

                # Unpack the budget record into separate variables
                (
                    budget_id,
                    category,
                    monthly_limit,
                    budget_month,
                    budget_year
                ) = record

                # Create a Budget object using the retrieved information
                budget = Budget(
                    category,
                    monthly_limit,
                    budget_month,
                    budget_year
                )

                # Get the spending details and budget status
                status = self.finance.get_budget_status(budget)

                # Create a string containing the budget information
                details = (
                    f"{category}  |  "
                    f"Limit: EUR {monthly_limit:.2f}  |  "
                    f"Spent: EUR {status['total_spent']:.2f}  |  "
                    f"Remaining: EUR {status['remaining']:.2f}  |  "
                    f"{status['usage_percentage']:.1f}% used  |  "
                    f"{status['status']}"
                )

                # Create a label to display the budget details
                ctk.CTkLabel(
                    self.budget_list,
                    text=details,
                    anchor="w"
                ).pack(fill="x", padx=10, pady=8)

        # Handle errors related to the entered month or year
        except ValueError as error:

            # Display the validation error message
            messagebox.showerror("Invalid Input", str(error))

    # ---------------- ANALYTICS AND CHARTS ----------------

    # This method creates the Analytics tab
    def build_analytics_tab(self):

        # Get the Analytics tab so we can add widgets to it
        tab = self.tabs.tab("Analytics")

        # Create the heading for the analytics section
        title = ctk.CTkLabel(
            tab,
            text="Spending Analytics",
            font=("Arial", 22, "bold")
        )

        # Display the heading
        title.pack(pady=20)

        # Create an input field to enter the year for the monthly chart
        self.analytics_year_entry = ctk.CTkEntry(
            tab,
            placeholder_text="Enter year"
        )

        # Automatically fill the year field with the current year
        self.analytics_year_entry.insert(0, str(date.today().year))

        # Display the year input field
        self.analytics_year_entry.pack(pady=10)

        # Create a button to display the monthly spending chart
        monthly_button = ctk.CTkButton(
            tab,
            text="Show Monthly Spending Chart",
            command=self.show_monthly_chart
        )

        # Display the monthly chart button
        monthly_button.pack(pady=12)

        # Create a button to display the category spending chart
        category_button = ctk.CTkButton(
            tab,
            text="Show Category Spending Chart",
            command=self.show_category_chart
        )

        # Display the category chart button
        category_button.pack(pady=12)

    # This method displays the monthly spending chart for a selected year
    def show_monthly_chart(self):

        # Use try to validate the entered year and display the chart
        try:
            # Convert the entered year into an integer
            year = int(self.analytics_year_entry.get())

            # Check whether the entered year is valid
            if year < 1900:
                raise ValueError("Please enter a valid year.")

            # Get all transactions from the finance service
            transactions = self.finance.get_all_transactions()

            # Calculate the monthly spending for the selected year
            # Only EUR transactions are included in this calculation
            monthly_spending = self.analytics.get_monthly_spending(
                transactions,
                year,
                currency="EUR"
            )

            # Send the monthly spending data to the chart service
            # The chart service creates and displays the chart
            self.chart_service.show_monthly_spending_chart(
                monthly_spending,
                year,
                currency="EUR"
            )

        # Handle errors related to the entered year
        except ValueError as error:

            # Display the validation error message
            messagebox.showerror("Invalid Input", str(error))

    # This method displays spending by category
    def show_category_chart(self):

        # Get all transactions from the finance service
        transactions = self.finance.get_all_transactions()

        # Calculate the spending for each category
        # Only EUR transactions are included
        category_spending = self.analytics.get_category_spending(
            transactions,
            currency="EUR"
        )

        # Check whether any category spending data is available
        if not category_spending:

            # Display a message if there is no expense data
            messagebox.showinfo(
                "No Data",
                "No expense data available for the category chart."
            )

            # Stop the method if no data is available
            return

        # Send the category spending data to the chart service
        # The chart service creates and displays the chart
        self.chart_service.show_category_spending_chart(
            category_spending,
            currency="EUR"
        )
            # ---------------- CURRENCY CONVERTER ----------------

    # This method creates the Currency tab
    def build_currency_tab(self):

        # Get the Currency tab so we can add widgets to it
        tab = self.tabs.tab("Currency")

        # Create the heading for the currency converter
        title = ctk.CTkLabel(
            tab,
            text="Currency Converter",
            font=("Arial", 22, "bold")
        )

        # Display the heading
        title.pack(pady=25)

        # Create an input field to enter the amount to convert
        self.currency_amount_entry = ctk.CTkEntry(
            tab,
            placeholder_text="Enter amount"
        )

        # Display the amount input field
        self.currency_amount_entry.pack(pady=12)

        # Create a dropdown menu to select the original currency
        self.base_currency_menu = ctk.CTkOptionMenu(
            tab,
            values=["EUR", "USD", "INR", "GBP"]
        )

        # Set EUR as the default original currency
        self.base_currency_menu.set("EUR")

        # Display the original currency dropdown menu
        self.base_currency_menu.pack(pady=12)

        # Create a dropdown menu to select the currency to convert into
        self.target_currency_menu = ctk.CTkOptionMenu(
            tab,
            values=["INR", "EUR", "USD", "GBP"]
        )

        # Set INR as the default target currency
        self.target_currency_menu.set("INR")

        # Display the target currency dropdown menu
        self.target_currency_menu.pack(pady=12)

        # Create a button to convert the entered amount
        convert_button = ctk.CTkButton(
            tab,
            text="Convert Currency",
            command=self.convert_currency
        )

        # Display the Convert Currency button
        convert_button.pack(pady=15)

        # Create a label to display the conversion result
        self.conversion_result = ctk.CTkLabel(
            tab,
            text="Your conversion result will appear here.",
            font=("Arial", 18, "bold")
        )

        # Display the result label
        self.conversion_result.pack(pady=20)

    # This method converts an amount from one currency to another
    def convert_currency(self):

        # Use try to validate the amount and perform the conversion
        try:
            # Convert the entered amount into a number
            amount = float(self.currency_amount_entry.get())

            # Check whether the amount is greater than zero
            if amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            # Get the selected original currency
            base = self.base_currency_menu.get()

            # Get the selected target currency
            target = self.target_currency_menu.get()

            # Send the amount and currencies to the currency service
            # The currency service handles the API request and conversion
            result = self.currency_service.convert_currency(
                amount,
                base,
                target
            )

            # Update the label with the conversion result
            self.conversion_result.configure(
                text=f"{amount:.2f} {base} = {result:.2f} {target}"
            )

        # Handle invalid input such as an incorrect amount
        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid amount."
            )

        # Handle errors related to the currency API or connection
        except ConnectionError as error:
            messagebox.showerror("API Error", str(error))

        # Handle any other unexpected errors
        except Exception as error:
            messagebox.showerror("Error", str(error))

    # ---------------- FILE EXPORT AND IMPORT ----------------

    # This method creates the Data tab
    def build_data_tab(self):

        # Get the Data tab so we can add widgets to it
        tab = self.tabs.tab("Data")

        # Create the heading for data management
        title = ctk.CTkLabel(
            tab,
            text="Data Management",
            font=("Arial", 22, "bold")
        )

        # Display the heading
        title.pack(pady=(25, 5))

        # Create a subtitle explaining the purpose of the Data tab
        subtitle = ctk.CTkLabel(
            tab,
            text="Save, view and restore your financial records.",
            font=("Arial", 14)
        )

        # Display the subtitle
        subtitle.pack(pady=(0, 20))

        # ---------------- SPREADSHEET EXPORT ----------------

        # Create a heading for the Excel export section
        ctk.CTkLabel(
            tab,
            text="Export to Excel",
            font=("Arial", 15, "bold")
        ).pack(pady=(10, 2))

        # Explain what will be included in the Excel workbook
        ctk.CTkLabel(
            tab,
            text="Save your transactions, financial summary and charts as an Excel workbook (.xlsx).",
            font=("Arial", 12)
        ).pack(pady=(0, 5))

        # Create a button to export the financial data to Excel
        # Clicking it calls the export_csv method
        ctk.CTkButton(
            tab,
            text="Export Spreadsheet",
            width=280,
            command=self.export_csv
        ).pack(pady=5)

        # ---------------- DATA BACKUP ----------------

        # Create a heading for the JSON backup section
        ctk.CTkLabel(
            tab,
            text="Create a Data Backup",
            font=("Arial", 15, "bold")
        ).pack(pady=(15, 2))

        # Explain that the backup will be saved in JSON format
        ctk.CTkLabel(
            tab,
            text="Save your transaction data for future restoration (JSON).",
            font=("Arial", 12)
        ).pack(pady=(0, 5))

        # Create a button to save a JSON backup
        # Clicking it calls the export_json method
        ctk.CTkButton(
            tab,
            text="Create Backup",
            width=280,
            command=self.export_json
        ).pack(pady=5)

        # ---------------- TEXT REPORT ----------------

        # Create a heading for the text report section
        ctk.CTkLabel(
            tab,
            text="Create a Readable Report",
            font=("Arial", 15, "bold")
        ).pack(pady=(15, 2))

        # Explain that the report will be saved in TXT format
        ctk.CTkLabel(
            tab,
            text="Save your transactions as a simple text file (TXT).",
            font=("Arial", 12)
        ).pack(pady=(0, 5))

        # Create a button to export the transactions to a text file
        # Clicking it calls the export_txt method
        ctk.CTkButton(
            tab,
            text="Export Text Report",
            width=280,
            command=self.export_txt
        ).pack(pady=5)

        # ---------------- RESTORE BACKUP ----------------

        # Create a heading for the backup restoration section
        ctk.CTkLabel(
            tab,
            text="Restore Previous Transactions",
            font=("Arial", 15, "bold")
        ).pack(pady=(15, 2))

        # Explain that transactions can be restored from a JSON backup
        ctk.CTkLabel(
            tab,
            text="Import transactions from a previously saved JSON backup.",
            font=("Arial", 12)
        ).pack(pady=(0, 5))

        # Create a button to import a previously saved backup
        # Clicking it calls the import_json method
        ctk.CTkButton(
            tab,
            text="Restore Backup",
            width=280,
            command=self.import_json
        ).pack(pady=5)

    # This method exports transactions into a JSON file
    def export_json(self):

        # Get all transactions from the finance service
        transactions = self.finance.get_all_transactions()

        # Check whether any transactions are available
        if not transactions:

            # Display a message if there is no data to export
            messagebox.showinfo(
                "No Data",
                "There are no transactions to export."
            )

            # Stop the method if there is no data
            return

        # Send the transactions to the file service for JSON export
        if self.file_service.export_to_json(transactions):

            # Display a success message if the export was successful
            messagebox.showinfo(
                "Export Successful",
                "Transactions exported to data/transactions.json"
            )

        else:

            # Display an error message if the export failed
            messagebox.showerror(
                "Export Failed",
                "Unable to export the JSON backup."
            )

    # This method exports the financial information to an Excel workbook
    def export_csv(self):

        # Get all transactions from the finance service
        transactions = self.finance.get_all_transactions()

        # Check whether any transactions are available
        if not transactions:

            # Display a message if there is no data to export
            messagebox.showinfo(
                "No Data",
                "There are no transactions to export."
            )

            # Stop the method if there is no data
            return

        # Send the transactions to the file service for Excel export
        result = self.file_service.export_to_excel(transactions)

        # Check whether the Excel export was successful
        if result is True:

            # Display a success message with details of the workbook
            messagebox.showinfo(
                "Export Successful",
                "Your Personal Finance Report has been created!\n\n"
                "Your Excel workbook includes:\n\n"
                "1. Financial Dashboard\n"
                "2. Transaction Details\n"
                "3. Monthly Spending Bar Charts\n"
                "4. Category Spending Pie Charts\n\n"
                "All information is saved in one Excel file."
            )

        # Check whether the Excel export failed
        elif result is False:

            # Display an error message if the export failed
            messagebox.showerror(
                "Export Failed",
                "Unable to create the Excel report. Please try again."
            )

    # This method exports transactions into a TXT file
    def export_txt(self):

        # Get all transactions from the finance service
        transactions = self.finance.get_all_transactions()

        # Check whether any transactions are available
        if not transactions:

            # Display a message if there is no data to export
            messagebox.showinfo(
                "No Data",
                "There are no transactions to export."
            )

            # Stop the method if there is no data
            return

        # Send the transactions to the file service for text export
        if self.file_service.export_to_txt(transactions):

            # Display a success message if the export was successful
            messagebox.showinfo(
                "Export Successful",
                "Transactions exported to data/transactions.txt"
            )

        else:

            # Display an error message if the export failed
            messagebox.showerror(
                "Export Failed",
                "Unable to export transactions to TXT."
            )

    # This method imports transactions from a JSON backup
    def import_json(self):

        # Ask the file service to read the JSON backup
        imported_data = self.file_service.import_from_json()

        # Check whether any data was imported from the file
        if not imported_data:

            # Display a message if the backup contains no transactions
            messagebox.showinfo(
                "No Data",
                "No transactions found in the JSON file."
            )

            # Stop the method if there is no data
            return

        # Get the transactions that are already stored in the database
        existing_transactions = self.finance.get_all_transactions()

        # Create a set containing details of the existing transactions
        # A set makes it easier to check whether a transaction already exists
        existing_keys = {
            (
                row[1],                 # Transaction type
                float(row[2]),           # Amount
                row[3],                  # Category
                row[4],                  # Description
                str(row[5])[:10],        # Transaction date
                row[6]                   # Currency
            )
            for row in existing_transactions
        }

        # Count how many transactions are successfully imported
        imported_count = 0

        # Count how many transactions are skipped
        skipped_count = 0

        # Loop through each transaction in the imported data
        for row in imported_data:

            # Use try to check and process each imported record
            try:

                # Check whether the record is a list or tuple
                # and whether it contains at least seven values
                if not isinstance(row, (list, tuple)) or len(row) < 7:

                    # Increase the skipped count if the record is invalid
                    skipped_count += 1

                    # Skip this record and move to the next one
                    continue

                # Get the transaction type and convert it to lowercase
                transaction_type = str(row[1]).lower()

                # Convert the amount into a number
                amount = float(row[2])

                # Get the category
                category = str(row[3])

                # Get the description
                description = str(row[4])

                # Convert the imported date into a date object
                transaction_date = date.fromisoformat(str(row[5])[:10])

                # Get the currency
                currency = str(row[6])

                # Create a key using the transaction details
                # This key is used to check for duplicate transactions
                key = (
                    transaction_type,
                    amount,
                    category,
                    description,
                    str(transaction_date),
                    currency
                )

                # Check whether the transaction already exists
                if key in existing_keys:

                    # Increase the skipped count for duplicate transactions
                    skipped_count += 1

                    # Skip this transaction
                    continue

                # Create a Transaction object using the imported information
                transaction = Transaction(
                    transaction_type,
                    amount,
                    category,
                    description,
                    transaction_date,
                    currency
                )

                # Send the transaction to the finance service to save it
                self.finance.add_transaction(transaction)

                # Add the key to the set to prevent duplicates
                # within the same import operation
                existing_keys.add(key)

                # Increase the imported count
                imported_count += 1

            # Handle invalid data that cannot be converted or processed
            except (ValueError, TypeError, IndexError):

                # Increase the skipped count for the invalid record
                skipped_count += 1

        # Display a summary of the import operation
        messagebox.showinfo(
            "Import Summary",
            f"Imported: {imported_count}\nSkipped: {skipped_count}"
        )

        # Refresh the overview and transaction history after importing
        self.refresh_all()

    # ---------------- REFRESH AND RUN ----------------

    # This method refreshes the main dashboard information
    def refresh_all(self):

        # Refresh the financial summary on the Overview tab
        self.refresh_overview()

        # Refresh the transaction history
        self.refresh_transactions()

    # This method starts the application
    def run(self):

        # mainloop keeps the GUI running
        # It waits for the user to interact with the application
        self.root.mainloop()