
# Import requests to send HTTP requests to the currency API.
import requests

# Import math to check whether numbers are valid and finite.
import math


# This class handles exchange rates and currency conversion.
class CurrencyService:
    # Retrieve exchange rates and convert currencies using an external API.

    # Store the API URL used to retrieve exchange rates.
    # The base currency will be inserted into this URL.
    API_URL = "https://open.er-api.com/v6/latest/{}"

    # This method retrieves the exchange rate between two currencies.
    def get_exchange_rate(self, base_currency, target_currency):
        # Get the exchange rate between two currencies.

        # Check whether both currency codes are strings.
        if not isinstance(base_currency, str) or not isinstance(target_currency, str):

            # Raise an error if the currency codes are not text.
            raise ValueError("Currency codes must be text.")

        # Remove extra spaces and convert the base currency to uppercase.
        base_currency = base_currency.strip().upper()

        # Remove extra spaces and convert the target currency to uppercase.
        target_currency = target_currency.strip().upper()

        # Check whether either currency code is empty.
        if not base_currency or not target_currency:

            # Raise an error if a currency code is missing.
            raise ValueError("Currency codes cannot be empty.")

        # Check whether both currency codes contain exactly three letters.
        if (
            len(base_currency) != 3
            or not base_currency.isalpha()
            or len(target_currency) != 3
            or not target_currency.isalpha()
        ):

            # Raise an error if the currency codes are not valid.
            raise ValueError("Please enter valid three-letter currency codes.")

        # Use try to handle errors that may occur while contacting the API.
        try:

            # Send a GET request to the API using the base currency.
            # The timeout prevents the request from waiting too long.
            response = requests.get(
                self.API_URL.format(base_currency),
                timeout=10
            )

            # Check whether the HTTP request was successful.
            response.raise_for_status()

            # Convert the API response into a Python dictionary.
            data = response.json()

        # Handle network and HTTP request errors.
        except requests.RequestException as error:

            # Raise a connection error with details about the problem.
            raise ConnectionError(
                f"Unable to retrieve exchange rates: {error}"
            ) from error

        # Check whether the API response is a dictionary.
        if not isinstance(data, dict):

            # Raise an error if the response format is invalid.
            raise ValueError("Invalid response received from the currency API.")

        # Check whether the API reports a successful response.
        if data.get("result") != "success":

            # Raise an error if the API request was unsuccessful.
            raise ValueError(
                "The currency API returned an unsuccessful response."
            )

        # Get the exchange rate information from the API response.
        rates = data.get("rates")

        # Check whether the exchange rates are stored in a dictionary.
        if not isinstance(rates, dict):

            # Raise an error if exchange rate information is unavailable.
            raise ValueError("Exchange rate information is unavailable.")

        # Use try to retrieve and validate the requested exchange rate.
        try:

            # Get the target currency rate and convert it to a float.
            rate = float(rates[target_currency])

            # Check whether the rate is a finite positive number.
            if not math.isfinite(rate) or rate <= 0:

                # Raise an error if the exchange rate is invalid.
                raise ValueError("Invalid exchange rate received.")

            # Return the valid exchange rate.
            return rate

        # Handle missing rates or invalid rate values.
        except (KeyError, TypeError, ValueError) as error:

            # Raise an error if the target currency rate is unavailable.
            raise ValueError(
                f"Exchange rate not available for {target_currency}."
            ) from error

    # This method converts an amount from one currency into another.
    def convert_currency(self, amount, base_currency, target_currency):
        # Convert an amount from one currency to another.

        # Use try to convert the entered amount into a float.
        try:

            # Convert the amount into a numeric value.
            amount = float(amount)

        # Handle cases where the amount cannot be converted to a number.
        except (TypeError, ValueError) as error:

            # Raise an error if the entered amount is invalid.
            raise ValueError("Please enter a valid amount.") from error

        # Check whether the amount is finite and greater than zero.
        if not math.isfinite(amount) or amount <= 0:

            # Raise an error if the amount is zero, negative or invalid.
            raise ValueError("Amount must be greater than zero.")

        # Retrieve the exchange rate for the selected currencies.
        exchange_rate = self.get_exchange_rate(
            base_currency,
            target_currency
        )

        # Multiply the original amount by the exchange rate.
        converted_amount = amount * exchange_rate

        # Round the converted amount to two decimal places and return it.
        return round(converted_amount, 2)
