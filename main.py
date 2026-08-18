import MetaTrader5 as mt5

from app.data.mt5_client import MT5Client
from app.data.market_data import MarketData
from app.strategy.gold_strategy import GoldStrategy


def main():
    print("Starting Gold strategy bot...")
    client = MT5Client()

    if not client.connect():
        print("MetaTrader 5 connection failed. Make sure MT5 is running and logged in.")
        return

    try:
        gold_symbols = client.find_gold_symbols()
        print("\nPossible Gold Symbols:")
        for symbol in gold_symbols:
            print(f" - {symbol}")

        if not gold_symbols:
            print("No gold symbols found. Exiting.")
            return

        symbol = gold_symbols[0]
        print(f"\nUsing symbol: {symbol}")

        market_data = MarketData(symbol)
        df = market_data.get_bars(timeframe=mt5.TIMEFRAME_M15, count=2000)

        if df.empty:
            print(f"No data retrieved for {symbol}. Exiting.")
            return

        strategy = GoldStrategy()
        df = strategy.prepare_data(df)
        signal = strategy.get_signal(df)
        latest = df.iloc[-2]

        print("\nLatest completed candle:")
        print(f"Time: {latest['time']}")
        print(f"Close: {latest['close']}")
        print(f"EMA 20: {latest['ema_20']:.2f}")
        print(f"EMA 50: {latest['ema_50']:.2f}")
        print(f"EMA 200: {latest['ema_200']:.2f}")
        print(f"RSI: {latest['rsi_14']:.2f}")
        print(f"ATR: {latest['atr_14']:.2f}")

        print("\nStrategy Signal:")
        print(signal)
    finally:
        client.disconnect()


if __name__ == "__main__":
    main()
