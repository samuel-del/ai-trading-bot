import pandas as pd


def ema(series: pd.Series, period: int) -> pd.Series:
    return series.ewm(span=period, adjust=False).mean()


def rsi(series: pd.Series, period: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    avg_gain = gain.ewm(alpha=1 / period, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / period, adjust=False).mean()
    rs = avg_gain / avg_loss.replace(0, pd.NA)
    rsi_value = 100 - (100 / (1 + rs))
    return rsi_value.fillna(50)


def atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
    previous_close = df['close'].shift(1)
    high_low = df['high'] - df['low']
    high_close = (df['high'] - previous_close).abs()
    low_close = (df['low'] - previous_close).abs()

    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    atr_value = tr.ewm(alpha=1 / period, adjust=False).mean()
    return atr_value
