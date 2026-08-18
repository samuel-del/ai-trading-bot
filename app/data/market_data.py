import MetaTrader5 as mt5
import pandas as pd


class MarketData:
    def __init__(self, symbol: str):
        self.symbol = symbol

    def ensure_symbol_available(self) -> bool:
        info = mt5.symbol_info(self.symbol)
        if info is None:
            print(f"Symbol {self.symbol} not found, error code: {mt5.last_error()}")
            return False

        if not info.visible:
            if not mt5.symbol_select(self.symbol, True):
                print(f"Failed to select symbol {self.symbol}, error code: {mt5.last_error()}")
                return False
        return True

    def get_bars(self, timeframe=mt5.TIMEFRAME_M15, count=1000) -> pd.DataFrame:
        if not self.ensure_symbol_available():
            return pd.DataFrame()

        rates = mt5.copy_rates_from_pos(self.symbol, timeframe, 0, count)
        if rates is None:
            print(f"Failed to get bars for {self.symbol}, error code: {mt5.last_error()}")
            return pd.DataFrame()

        df = pd.DataFrame(rates)
        df['time'] = pd.to_datetime(df['time'], unit='s')
        return df
