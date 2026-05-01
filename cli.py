import argparse
from binance.client import Client
import logging

API_KEY = "wzHe8Pmv65jyzaeSKo47CvVkx4luchJIf6ENaovF3tGjCnpbcOkWD4ahc5Vvhd0V"
API_SECRET = "IYoXuTtE0Nnm71dSntw7qv7tXzVsq7t8xUfg4rJG7YrCyjbqpWgyho5FJO5uX9xP"

logging.basicConfig(
    filename='bot.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

client = Client(API_KEY, API_SECRET)
client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'

def place_order(symbol, side, order_type, quantity, price=None):
    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            if price is None:
                print("Price required for LIMIT order")
                return

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )

        print("Order Success")
        print(order)

        logging.info(f"Order Success: {order}")

    except Exception as e:
        print("Error:", str(e))
        logging.error(f"Error: {str(e)}")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument('--symbol', required=True)
    parser.add_argument('--side', required=True)
    parser.add_argument('--type', required=True)
    parser.add_argument('--quantity', type=float, required=True)
    parser.add_argument('--price', type=float)

    args = parser.parse_args()

    place_order(
        args.symbol,
        args.side.upper(),
        args.type.upper(),
        args.quantity,
        args.price
    )


if __name__ == "__main__":
    main()