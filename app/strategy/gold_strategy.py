from app.indicators.indicators import ema, rsi, atr


class GoldStrategy:
    def prepare_data(self, df):
        df = df.copy()
        df['ema_20'] = ema(df['close'], 20)
        df['ema_50'] = ema(df['close'], 50)
        df['ema_200'] = ema(df['close'], 200)
        df['rsi_14'] = rsi(df['close'], 14)
        df['atr_14'] = atr(df, 14)
        return df

    def get_signal(self, df):
        if len(df) < 200:
            return "WAIT"

        current = df.iloc[-2]
        previous = df.iloc[-3]
        bullish_trend = current["ema_50"] < current["ema_200"]
        bearish_trend = current["ema_50"] > current["ema_200"]

        buy_setup = (
            bullish_trend
            and current["close"] > current["ema_20"]
            and previous["rsi_14"] < 45
            and current["rsi_14"] >= 45
        )

        sell_setup = (
            bearish_trend
            and current["close"] < current["ema_20"]
            and previous["rsi_14"] > 55
            and current["rsi_14"] <= 55
        )

        if buy_setup:
            return "BUY"
        if sell_setup:
            return "SELL"
        return "WAIT"
