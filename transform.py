def transform_rates(data, currencies_of_interest):
    rates = data["rates"]
    date = data["date"]
    rows = []
    for currency in currencies_of_interest:
        if currency in rates:
            rows.append((currency, rates[currency], date))
    return rows

if __name__ == "__main__":
    sample_data = {
        "rates": {"EUR": 0.858, "GBP": 0.736, "INR": 95.5},
        "date": "2026-08-27"
    }
    result = transform_rates(sample_data, ["EUR", "GBP"])
    print(result)