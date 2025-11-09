# Currency Converter

# Predefined exchange rates (approximate and editable)
# Base currency: 1 USD
exchange_rates = {
    'USD': 1.0,
    'INR': 83.2,
    'EUR': 0.92,
    'GBP': 0.78,
    'JPY': 151.3,
    'AUD': 1.52,
    'CAD': 1.36,
    'CNY': 7.13
}

print("===== OFFLINE CURRENCY CONVERTER =====")
print("Available currencies:", ", ".join(exchange_rates.keys()))

try:
    amount = float(input("\nEnter amount: "))
    from_currency = input("From currency (e.g., USD, INR): ").upper()
    to_currency = input("To currency (e.g., USD, INR): ").upper()

    if from_currency in exchange_rates and to_currency in exchange_rates:
        # Convert using relative rate to USD
        amount_in_usd = amount / exchange_rates[from_currency]
        converted_amount = amount_in_usd * exchange_rates[to_currency]

        print(f"\n{amount:.2f} {from_currency} = {converted_amount:.2f} {to_currency}")
    else:
        print("\nError: Unsupported currency code.")
except ValueError:
    print("\nError: Please enter a valid numeric amount.")
