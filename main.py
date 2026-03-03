import argparse
import os
import requests
from dotenv import load_dotenv


def get_api_key(cli_key):
    if cli_key:
        return cli_key

    load_dotenv()
    return os.getenv("API_KEY")


def convert_currency(api_key, amount, base, target):
    base = base.upper()
    target = target.upper()

    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{base}/{target}/{amount}"

    response = requests.get(url)
    data = response.json()

    if data["result"] == "success":
        return data["conversion_result"]
    else:
        print("Error:", data.get("error-type", "Unknown error"))
        return None


def main():
    parser = argparse.ArgumentParser(description="Currency Converter CLI")

    parser.add_argument("--key", help="Your ExchangeRate API key")
    parser.add_argument("amount", type=float, help="Amount to convert")
    parser.add_argument("base", help="Base currency (e.g. USD)")
    parser.add_argument("target", help="Target currency (e.g. EUR)")

    args = parser.parse_args()

    api_key = get_api_key(args.key)

    if not api_key:
        print("No API key provided. Use --key or create a .env file.")
        return

    result = convert_currency(api_key, args.amount, args.base, args.target)

    if result:
        print(f"{args.amount} {args.base.upper()} = {result} {args.target.upper()}")


if __name__ == "__main__":
    main()