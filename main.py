from extract import fetch_exchange_rates
from transform import transform_rates
from load import load_to_sqlite


def main():
	data = fetch_exchange_rates()
	if data is None:
		return

	currencies_of_interest = ["EUR", "GBP", "INR"]
	rows = transform_rates(data, currencies_of_interest)
	load_to_sqlite(rows)
	print("Pipeline completed successfully.")


if __name__ == "__main__":
	main()

