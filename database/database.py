import sqlite3  # Import sqlite3 to work with the SQLite database


# This class is responsible for handling the database operations
class Database:

    # This constructor is called when a Database object is created
    # It sets the database file name, which is finance.db by default
    def __init__(self, database_name="finance.db"):
        self.database_name = database_name  # Store the database file name

    # This method connects the Python program to the SQLite database
    def connect(self):
        try:
            # Open a connection to the database file
            return sqlite3.connect(self.database_name)

        # If there is an error while connecting, display the error message
        except sqlite3.Error as error:
            print("Database connection error:", error)
            return None  # Return None if the connection fails

    # This method creates the transaction and budget tables if they do not exist
    def create_table(self):
        connection = self.connect()  # Connect to the database

        # If the connection failed, stop this method
        if connection is None:
            return

        try:
            # Create a cursor to execute SQL commands
            cursor = connection.cursor()

            # Create the transactions table to store income and expense details
            # IF NOT EXISTS prevents the table from being created again if it already exists
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    transaction_type TEXT NOT NULL,
                    amount REAL NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT,
                    transaction_date TEXT NOT NULL,
                    currency TEXT NOT NULL
                )
            """)

            # Create the budgets table to store monthly budget details
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS budgets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    monthly_limit REAL NOT NULL,
                    month INTEGER NOT NULL,
                    year INTEGER NOT NULL,
                    UNIQUE(category, month, year)
                )
            """)

            # Save the table creation changes to the database
            connection.commit()
            print("Database tables created successfully.")

        # Handle errors that may occur while creating the tables
        except sqlite3.Error as error:
            print("Table creation error:", error)

        # Close the database connection after completing the operation
        finally:
            connection.close()

    # This method saves a new transaction into the database
    def add_transaction(self, transaction):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return False
        if connection is None:
            return False

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # INSERT is used to add a new transaction into the table
            # The question marks are placeholders for the transaction values
            cursor.execute("""
                INSERT INTO transactions (
                    transaction_type,
                    amount,
                    category,
                    description,
                    transaction_date,
                    currency
                )
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                transaction.transaction_type,
                transaction.amount,
                transaction.category,
                transaction.description,
                str(transaction.transaction_date),
                transaction.currency
            ))

            # Save the new transaction to the database
            connection.commit()
            print("Transaction saved successfully.")
            return True  # Return True when the transaction is saved

        # Handle errors that may occur while saving the transaction
        except sqlite3.Error as error:
            print("Transaction saving error:", error)
            return False  # Return False if saving fails

        # Close the database connection
        finally:
            connection.close()

    # This method retrieves all transactions from the database
    def get_transactions(self):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return an empty list
        if connection is None:
            return []

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # SELECT is used to retrieve data from the transactions table
            # ORDER BY arranges transactions by date, newest first
            # id DESC also sorts transactions by ID in descending order
            cursor.execute("""
                SELECT *
                FROM transactions
                ORDER BY transaction_date DESC, id DESC
            """)

            # fetchall() returns all the records retrieved from the query
            return cursor.fetchall()

        # Handle errors that may occur while retrieving transactions
        except sqlite3.Error as error:
            print("Transaction retrieval error:", error)
            return []  # Return an empty list if retrieval fails

        # Close the database connection
        finally:
            connection.close()

    # This method updates the details of an existing transaction
    def update_transaction(self, transaction_id, transaction):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return False
        if connection is None:
            return False

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # UPDATE is used to modify an existing transaction
            # WHERE id = ? ensures that only the selected transaction is updated
            cursor.execute("""
                UPDATE transactions
                SET transaction_type = ?,
                    amount = ?,
                    category = ?,
                    description = ?,
                    transaction_date = ?,
                    currency = ?
                WHERE id = ?
            """, (
                transaction.transaction_type,
                transaction.amount,
                transaction.category,
                transaction.description,
                str(transaction.transaction_date),
                transaction.currency,
                transaction_id
            ))

            # Save the updated transaction to the database
            connection.commit()

            # rowcount tells us how many rows were affected by the query
            if cursor.rowcount > 0:
                print("Transaction updated successfully.")
                return True

            # If no row was updated, the transaction ID was not found
            print("Transaction not found.")
            return False

        # Handle errors that may occur while updating the transaction
        except sqlite3.Error as error:
            print("Transaction update error:", error)
            return False

        # Close the database connection
        finally:
            connection.close()

    # This method deletes an existing transaction from the database
    def delete_transaction(self, transaction_id):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return False
        if connection is None:
            return False

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # DELETE is used to remove a transaction from the table
            # WHERE id = ? ensures that only the selected transaction is deleted
            cursor.execute("""
                DELETE FROM transactions
                WHERE id = ?
            """, (transaction_id,))

            # Save the deletion to the database
            connection.commit()

            # Check if any transaction was deleted
            if cursor.rowcount > 0:
                print("Transaction deleted successfully.")
                return True

            # If no transaction was deleted, the ID was not found
            print("Transaction not found.")
            return False

        # Handle errors that may occur while deleting the transaction
        except sqlite3.Error as error:
            print("Transaction deletion error:", error)
            return False

        # Close the database connection
        finally:
            connection.close()

    # This method saves a new budget or updates an existing monthly budget
    def add_budget(self, budget):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return False
        if connection is None:
            return False

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # INSERT adds a new budget to the budgets table
            # If the same category, month and year already exist,
            # ON CONFLICT updates the monthly limit instead of adding another row
            cursor.execute("""
                INSERT INTO budgets (
                    category,
                    monthly_limit,
                    month,
                    year
                )
                VALUES (?, ?, ?, ?)
                ON CONFLICT(category, month, year)
                DO UPDATE SET monthly_limit = excluded.monthly_limit
            """, (
                budget.category,
                budget.monthly_limit,
                budget.month,
                budget.year
            ))

            # Save the budget changes to the database
            connection.commit()
            print("Budget saved successfully.")
            return True

        # Handle errors that may occur while saving the budget
        except sqlite3.Error as error:
            print("Budget saving error:", error)
            return False

        # Close the database connection
        finally:
            connection.close()

    # This method retrieves budgets for a particular month and year
    def get_budgets(self, month, year):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return an empty list
        if connection is None:
            return []

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # SELECT retrieves budgets for the selected month and year
            # ORDER BY category arranges the budgets alphabetically by category
            cursor.execute("""
                SELECT *
                FROM budgets
                WHERE month = ? AND year = ?
                ORDER BY category
            """, (month, year))

            # Return all the budgets retrieved from the query
            return cursor.fetchall()

        # Handle errors that may occur while retrieving budgets
        except sqlite3.Error as error:
            print("Budget retrieval error:", error)
            return []

        # Close the database connection
        finally:
            connection.close()

    # This method calculates the total expenses for a category in a selected month
    def get_category_spending(self, category, month, year):
        connection = self.connect()  # Connect to the database

        # If the connection failed, return 0.0
        if connection is None:
            return 0.0

        try:
            # Create a cursor to execute the SQL command
            cursor = connection.cursor()

            # SUM(amount) adds together all matching expense amounts
            # COALESCE returns 0 if there are no matching records
            # LOWER(category) allows category names to be compared without case differences
            # substr(transaction_date, 1, 7) extracts the year and month from the date
            # Only EUR expenses are included in this calculation
            cursor.execute("""
                SELECT COALESCE(SUM(amount), 0)
                FROM transactions
                WHERE transaction_type = 'expense'
                AND LOWER(category) = LOWER(?)
                AND substr(transaction_date, 1, 7) = ?
                AND currency = 'EUR'
            """, (
                category,
                f"{year:04d}-{month:02d}"
            ))

            # fetchone() retrieves the result row
            # [0] accesses the first value in that row, which is the total spending
            return cursor.fetchone()[0]

        # Handle errors that may occur while calculating category spending
        except sqlite3.Error as error:
            print("Spending calculation error:", error)
            return 0.0

        # Close the database connection
        finally:
            connection.close()