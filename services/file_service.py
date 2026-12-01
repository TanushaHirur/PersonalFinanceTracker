# Import defaultdict to store and group financial totals.
from collections import defaultdict

# Import modules for JSON, CSV and file/folder operations.
import json
import csv
import os

# Import tkinter to display a file-saving window.
import tkinter as tk
from tkinter import filedialog

# Import tools for creating and formatting Excel workbooks.
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.utils import get_column_letter


# This class handles exporting and importing financial data.
class FileService:

    # Set the folder where the exported files will be stored.
    def __init__(self, data_folder="data"):
        self.data_folder = data_folder

        # Create the folder if it does not already exist.
        os.makedirs(self.data_folder, exist_ok=True)

    # Export transactions to a JSON file.
    def export_to_json(self, transactions):

        # Create the path for the JSON file.
        file_path = os.path.join(
            self.data_folder, "transactions.json"
        )

        try:
            # Open the file in write mode.
            # UTF-8 supports different types of text and characters.
            with open(file_path, "w", encoding="utf-8") as file:

                # Save the transactions in JSON format.
                # indent=4 makes the file easier to read.
                # default=str converts unsupported values into strings.
                json.dump(transactions, file, indent=4, default=str)

            # Display a success message.
            print("Transactions exported to JSON successfully.")

            # Return True to indicate that the export worked.
            return True

        # Handle errors related to files or JSON data.
        except (OSError, TypeError, ValueError) as error:

            # Display the error message.
            print("JSON export error:", error)

            # Return False if the export failed.
            return False

    # Export transactions to a CSV file.
    def export_to_csv(self, transactions):

        # Create the path for the CSV file.
        file_path = os.path.join(
            self.data_folder, "transactions.csv"
        )

        # Define the column names for the CSV file.
        headers = [
            "id", "transaction_type", "amount", "category",
            "description", "transaction_date", "currency"
        ]

        try:
            # Open the file in write mode.
            # newline="" prevents extra blank rows in CSV files.
            with open(file_path, "w", newline="", encoding="utf-8") as file:

                # Create a CSV writer to write data into the file.
                writer = csv.writer(file)

                # Write the column names as the first row.
                writer.writerow(headers)

                # Write all transaction records.
                writer.writerows(transactions)

            # Display a success message.
            print("Transactions exported to CSV successfully.")

            # Return True if the export worked.
            return True

        # Handle errors related to files or CSV data.
        except (OSError, csv.Error, TypeError) as error:

            # Display the error message.
            print("CSV export error:", error)

            # Return False if the export failed.
            return False

    # Export transactions to a plain text file.
    def export_to_txt(self, transactions):

        # Create the path for the TXT file.
        file_path = os.path.join(
            self.data_folder, "transactions.txt"
        )

        try:
            # Open the file in write mode.
            with open(file_path, "w", encoding="utf-8") as file:

                # Write the report title.
                file.write("PERSONAL FINANCE TRACKER\n")

                # Write a separator line.
                file.write("=" * 50 + "\n\n")

                # Check if there are any transactions.
                if not transactions:

                    # Write a message if the list is empty.
                    file.write("No transactions found.\n")

                else:
                    # Process each transaction separately.
                    for transaction in transactions:

                        # Check whether the transaction is a dictionary.
                        if isinstance(transaction, dict):

                            # Extract the transaction values from the dictionary.
                            values = [
                                transaction.get("id", ""),
                                transaction.get("transaction_type", ""),
                                transaction.get("amount", ""),
                                transaction.get("category", ""),
                                transaction.get("description", ""),
                                transaction.get("transaction_date", ""),
                                transaction.get("currency", "")
                            ]

                        else:
                            # Convert the transaction row into a list.
                            values = list(transaction)

                        # Check whether all required values are available.
                        if len(values) < 7:

                            # Raise an error if the data is incomplete.
                            raise ValueError("Invalid transaction data.")

                        # Write the transaction ID.
                        file.write(f"Transaction ID: {values[0]}\n")

                        # Write the transaction type.
                        file.write(f"Type: {values[1]}\n")

                        # Write the amount and currency.
                        file.write(f"Amount: {values[2]} {values[6]}\n")

                        # Write the transaction category.
                        file.write(f"Category: {values[3]}\n")

                        # Write the transaction description.
                        file.write(f"Description: {values[4]}\n")

                        # Write the transaction date.
                        file.write(f"Date: {values[5]}\n")

                        # Add a separator between transactions.
                        file.write("-" * 50 + "\n")

            # Display a success message.
            print("Transactions exported to TXT successfully.")

            # Return True if the export worked.
            return True

        # Handle file or data errors.
        except (OSError, TypeError, ValueError) as error:

            # Display the error message.
            print("TXT export error:", error)

            # Return False if the export failed.
            return False

    # Export all financial information into one Excel workbook.
    def export_to_excel(self, transactions):

        # Initialize the root window variable.
        root = None

        try:
            # Create a temporary tkinter window.
            root = tk.Tk()

            # Hide the temporary window.
            root.withdraw()

            # Keep the file-saving window above other windows.
            root.attributes("-topmost", True)

            # Open a dialog box to choose where to save the Excel file.
            file_path = filedialog.asksaveasfilename(
                parent=root,
                title="Save Financial Report",
                defaultextension=".xlsx",
                initialfile="Personal_Finance_Report.xlsx",
                filetypes=[("Excel Workbook", "*.xlsx")]
            )

            # Check if the user cancelled the save operation.
            if not file_path:

                # Display a cancellation message.
                print("Excel export cancelled.")

                # Return None if the user cancelled.
                return None

            # Convert transactions into dictionaries.
            records = []

            # Process each transaction.
            for row in transactions:

                # Check whether the transaction is already a dictionary.
                if isinstance(row, dict):

                    # Create a standard dictionary for the transaction.
                    record = {
                        "id": row.get("id"),
                        "transaction_type": str(
                            row.get("transaction_type", "")
                        ),
                        "amount": float(row.get("amount") or 0),
                        "category": row.get("category") or "Other",
                        "description": row.get("description") or "",
                        "transaction_date": str(
                            row.get("transaction_date", "")
                        ),
                        "currency": row.get("currency") or "EUR"
                    }

                else:
                    # Skip rows that do not contain enough information.
                    if len(row) < 7:
                        continue

                    # Convert the database row into a standard dictionary.
                    record = {
                        "id": row[0],
                        "transaction_type": str(row[1]),
                        "amount": float(row[2] or 0),
                        "category": row[3] or "Other",
                        "description": row[4] or "",
                        "transaction_date": str(row[5]),
                        "currency": row[6] or "EUR"
                    }

                # Add the converted transaction to the records list.
                records.append(record)

            # Create a new Excel workbook.
            workbook = Workbook()

            # Define common colours used for Excel formatting.
            dark_blue = "17365D"
            blue = "2874A6"
            light_blue = "D9EAF7"
            white = "FFFFFF"

            # Create a blue fill for table headers.
            header_fill = PatternFill(
                start_color=blue,
                end_color=blue,
                fill_type="solid"
            )

            # Create a dark blue fill for titles.
            title_fill = PatternFill(
                start_color=dark_blue,
                end_color=dark_blue,
                fill_type="solid"
            )

            # Create a thin border for cells.
            thin_border = Border(
                bottom=Side(style="thin", color="D9E1F2")
            )

            # Calculate income and expenses for each currency.
            currency_totals = defaultdict(
                lambda: {"income": 0, "expense": 0}
            )

            # Process each transaction record.
            for record in records:

                # Get the transaction currency.
                currency = record["currency"]

                # Get the transaction amount.
                amount = record["amount"]

                # Get the transaction type in lowercase.
                transaction_type = record["transaction_type"].lower()

                # Add the amount to income if it is an income record.
                if transaction_type == "income":
                    currency_totals[currency]["income"] += amount

                # Add the amount to expenses if it is an expense record.
                elif transaction_type == "expense":
                    currency_totals[currency]["expense"] += amount

            # SHEET 1: FINANCIAL DASHBOARD

            # Use the default worksheet for the dashboard.
            summary = workbook.active

            # Rename the worksheet.
            summary.title = "Dashboard"

            # Merge cells to create a wide title area.
            summary.merge_cells("A1:F1")

            # Add the dashboard title.
            summary["A1"] = "PERSONAL FINANCE DASHBOARD"

            # Format the title text.
            summary["A1"].font = Font(
                size=20, bold=True, color=white
            )

            # Apply the dark blue background to the title.
            summary["A1"].fill = title_fill

            # Centre the title.
            summary["A1"].alignment = Alignment(
                horizontal="center", vertical="center"
            )

            # Set the height of the title row.
            summary.row_dimensions[1].height = 38

            # Add a heading for the financial summary.
            summary["A3"] = "FINANCIAL SUMMARY"

            # Format the financial summary heading.
            summary["A3"].font = Font(
                size=14, bold=True, color=dark_blue
            )

            # Add an empty row.
            summary.append([])

            # Add column headings for the financial summary.
            summary.append([
                "Currency", "Total Income",
                "Total Expenses", "Balance"
            ])

            # Format the financial summary column headings.
            for cell in summary[5]:
                cell.font = Font(bold=True, color=white)
                cell.fill = header_fill
                cell.alignment = Alignment(horizontal="center")

            # Add the totals for each currency.
            for currency, totals in sorted(currency_totals.items()):
                summary.append([
                    currency,
                    totals["income"],
                    totals["expense"],
                    totals["income"] - totals["expense"]
                ])

            # Add a heading for the report overview.
            summary["A11"] = "Report Overview"

            # Format the report overview heading.
            summary["A11"].font = Font(
                size=14, bold=True, color=dark_blue
            )

            # Display the total number of transactions.
            summary["A12"] = "Total Transactions"
            summary["B12"] = len(records)

            # Count and display income transactions.
            summary["A13"] = "Income Records"
            summary["B13"] = sum(
                1 for r in records
                if r["transaction_type"].lower() == "income"
            )

            # Count and display expense transactions.
            summary["A14"] = "Expense Records"
            summary["B14"] = sum(
                1 for r in records
                if r["transaction_type"].lower() == "expense"
            )

            # Apply background colour and borders to summary rows.
            for row in range(6, 6 + len(currency_totals)):
                for cell in summary[row]:
                    cell.fill = PatternFill(
                        start_color=light_blue,
                        end_color=light_blue,
                        fill_type="solid"
                    )
                    cell.border = thin_border

            # SHEET 2: TRANSACTIONS

            # Create a worksheet for the transaction records.
            transactions_sheet = workbook.create_sheet("Transactions")

            # Define the column headings.
            transaction_headers = [
                "ID", "Type", "Amount", "Category",
                "Description", "Date", "Currency"
            ]

            # Write the column headings into the first row.
            transactions_sheet.append(transaction_headers)

            # Add all transactions to the worksheet.
            for record in records:
                transactions_sheet.append([
                    record["id"],
                    record["transaction_type"],
                    record["amount"],
                    record["category"],
                    record["description"],
                    record["transaction_date"],
                    record["currency"]
                ])

            # SHEET 3: MONTHLY SPENDING

            # Create a worksheet for monthly spending.
            monthly_sheet = workbook.create_sheet("Monthly Spending")

            # Store monthly spending totals.
            monthly_data = defaultdict(float)

            # Process each transaction.
            for record in records:

                # Only calculate spending for expense transactions.
                if record["transaction_type"].lower() == "expense":

                    # Extract the year and month from the transaction date.
                    month = record["transaction_date"][:7]

                    # Get the transaction currency.
                    currency = record["currency"]

                    # Check that a month value is available.
                    if month:

                        # Add the expense to the corresponding month and currency.
                        monthly_data[(currency, month)] += record["amount"]

            # Set the starting row for the monthly report.
            row_position = 1

            # Process each currency separately.
            for currency in sorted({key[0] for key in monthly_data}):

                # Add a title for the monthly spending section.
                monthly_sheet.cell(
                    row=row_position,
                    column=1,
                    value=f"Monthly Expenses ({currency})"
                ).font = Font(
                    size=14, bold=True, color=dark_blue
                )

                # Set the row where the column headings will be placed.
                header_row = row_position + 1

                # Add the column headings.
                monthly_sheet.cell(header_row, 1, "Month")
                monthly_sheet.cell(header_row, 2, "Expenses")

                # Format the column headings.
                for cell in monthly_sheet[header_row]:
                    cell.font = Font(bold=True, color=white)
                    cell.fill = header_fill

                # Get the months for the selected currency.
                months = sorted(
                    month for curr, month in monthly_data
                    if curr == currency
                )

                # Add the monthly expense values to the worksheet.
                for index, month in enumerate(
                    months, start=header_row + 1
                ):
                    monthly_sheet.cell(index, 1, month)

                    # Add the total expenses for the selected month.
                    monthly_sheet.cell(
                        index, 2, monthly_data[(currency, month)]
                    )

                # Create a chart if monthly data is available.
                if months:

                    # Create a bar chart.
                    chart = BarChart()

                    # Display the chart as columns.
                    chart.type = "col"

                    # Set the chart style.
                    chart.style = 10

                    # Set the chart title.
                    chart.title = f"Monthly Spending ({currency})"

                    # Label the vertical axis.
                    chart.y_axis.title = f"Amount ({currency})"

                    # Label the horizontal axis.
                    chart.x_axis.title = "Month"

                    # Select the expense values for the chart.
                    data = Reference(
                        monthly_sheet,
                        min_col=2,
                        min_row=header_row,
                        max_row=header_row + len(months)
                    )

                    # Select the month names for the chart.
                    categories = Reference(
                        monthly_sheet,
                        min_col=1,
                        min_row=header_row + 1,
                        max_row=header_row + len(months)
                    )

                    # Add the data to the chart.
                    chart.add_data(data, titles_from_data=True)

                    # Set the month names as chart categories.
                    chart.set_categories(categories)

                    # Set the chart height.
                    chart.height = 9

                    # Set the chart width.
                    chart.width = 16

                    # Add the chart to the worksheet.
                    monthly_sheet.add_chart(
                        chart, f"D{row_position}"
                    )

                # Move to the next section of the worksheet.
                row_position += max(len(months) + 5, 7)

            # SHEET 4: CATEGORY SPENDING

            # Create a worksheet for category spending.
            category_sheet = workbook.create_sheet("Category Spending")

            # Store spending totals for each category and currency.
            category_data = defaultdict(float)

            # Process each transaction.
            for record in records:

                # Only include expense transactions.
                if record["transaction_type"].lower() == "expense":

                    # Create a key using the currency and category.
                    key = (
                        record["currency"],
                        record["category"]
                    )

                    # Add the expense amount to the category total.
                    category_data[key] += record["amount"]

            # Set the starting row for the category report.
            row_position = 1

            # Process each currency separately.
            for currency in sorted({key[0] for key in category_data}):

                # Add a title for the category spending section.
                category_sheet.cell(
                    row=row_position,
                    column=1,
                    value=f"Category Expenses ({currency})"
                ).font = Font(
                    size=14, bold=True, color=dark_blue
                )

                # Set the row for the column headings.
                header_row = row_position + 1

                # Add the column headings.
                category_sheet.cell(header_row, 1, "Category")
                category_sheet.cell(header_row, 2, "Expenses")

                # Format the column headings.
                for cell in category_sheet[header_row]:
                    cell.font = Font(bold=True, color=white)
                    cell.fill = header_fill

                # Get the categories for the selected currency.
                categories = sorted(
                    category for curr, category in category_data
                    if curr == currency
                )

                # Add category names and spending amounts.
                for index, category in enumerate(
                    categories, start=header_row + 1
                ):
                    category_sheet.cell(index, 1, category)

                    # Add the spending amount for the category.
                    category_sheet.cell(
                        index, 2, category_data[(currency, category)]
                    )

                # Create a pie chart if category data is available.
                if categories:

                    # Create a pie chart.
                    chart = PieChart()

                    # Set the chart title.
                    chart.title = f"Spending by Category ({currency})"

                    # Set the chart style.
                    chart.style = 10

                    # Select the category expense values.
                    data = Reference(
                        category_sheet,
                        min_col=2,
                        min_row=header_row,
                        max_row=header_row + len(categories)
                    )

                    # Select the category names.
                    labels = Reference(
                        category_sheet,
                        min_col=1,
                        min_row=header_row + 1,
                        max_row=header_row + len(categories)
                    )

                    # Add spending data to the chart.
                    chart.add_data(data, titles_from_data=True)

                    # Set the category names as chart labels.
                    chart.set_categories(labels)

                    # Set the chart height.
                    chart.height = 9

                    # Set the chart width.
                    chart.width = 13

                    # Enable data labels on the pie chart.
                    chart.dataLabels = DataLabelList()

                    # Display percentages on the chart.
                    chart.dataLabels.showPercent = True

                    # Display lines connecting labels to chart sections.
                    chart.dataLabels.showLeaderLines = True

                    # Add the pie chart to the worksheet.
                    category_sheet.add_chart(
                        chart, f"D{row_position}"
                    )

                # Move to the next section of the worksheet.
                row_position += max(len(categories) + 5, 7)

            # FORMAT ALL WORKSHEETS

            # Apply common formatting to all worksheets.
            for sheet in workbook.worksheets:

                # Freeze the first row while scrolling.
                sheet.freeze_panes = "A2"

                # Hide the worksheet grid lines.
                sheet.sheet_view.showGridLines = False

                # Adjust the width of each column.
                for column_index, column in enumerate(
                    sheet.columns, start=1
                ):

                    # Get the Excel column letter.
                    # This also helps handle merged cells safely.
                    column_letter = get_column_letter(column_index)

                    # Find the longest value in the column.
                    max_length = max(
                        len(str(cell.value or ""))
                        for cell in column
                    )

                    # Set the column width based on its content.
                    # Keep the width between 14 and 35.
                    sheet.column_dimensions[column_letter].width = min(
                        max(max_length + 3, 14), 35
                    )

                # Align all cells vertically in the centre.
                for row in sheet.iter_rows():
                    for cell in row:
                        cell.alignment = Alignment(
                            vertical="center"
                        )

            # Format the transaction worksheet header.
            for cell in transactions_sheet[1]:
                cell.font = Font(bold=True, color=white)
                cell.fill = header_fill

            # Save the workbook to the selected file location.
            workbook.save(file_path)

            # Display a success message and the saved file path.
            print("Excel report exported successfully:", file_path)

            # Return True if the export worked.
            return True

        # Handle any errors that occur during Excel export.
        except Exception as error:

            # Display the error message.
            print("Excel export error:", error)

            # Return False if the export failed.
            return False

        # Always execute this section after the try or except block.
        finally:

            # Check whether the temporary tkinter window was created.
            if root is not None:

                # Close the temporary window.
                root.destroy()

    # Import transactions from a JSON file.
    def import_from_json(self):

        # Create the path for the JSON file.
        file_path = os.path.join(
            self.data_folder, "transactions.json"
        )

        try:
            # Open the JSON file in read mode.
            with open(file_path, "r", encoding="utf-8") as file:

                # Read and return the JSON data.
                return json.load(file)

        # Handle file errors and invalid JSON.
        except (OSError, json.JSONDecodeError) as error:

            # Display the error message.
            print("JSON import error:", error)

            # Return an empty list if importing fails.
            return []