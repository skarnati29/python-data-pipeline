import requests

def fetch_exchange_rates():
    try:
        response = requests.get("https://api.frankfurter.app/latest?from=USD")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"API request failed: {e}")
        return None

if __name__ == "__main__":
    data = fetch_exchange_rates()
    print(data)