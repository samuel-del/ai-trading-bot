import MetaTrader5 as mt5


class MT5Client:
    def __init__(self):
        self.connected = False

    def connect(self) -> bool:
        if not mt5.initialize():
            print(f"initialize() failed, error code: {mt5.last_error()}")
            return False

        self.connected = True
        terminal = mt5.terminal_info()
        account = mt5.account_info()
        print("Connected to MT5 terminal")

        if terminal:
            print(f"Terminal: {terminal.name}")
        if account:
            print(f"Account: {account.login}")
            print(f"Server: {account.server}")
            print(f"Balance: {account.balance}")
            print(f"Equity: {account.equity}")
        return True

    def disconnect(self):
        if self.connected:
            mt5.shutdown()
            self.connected = False
            print("Disconnected from MT5 terminal")

    def get_symbols(self):
        symbols = mt5.symbols_get()
        if symbols is None:
            print(f"Failed to get symbols, error code: {mt5.last_error()}")
            return []
        return symbols

    def find_gold_symbols(self):
        symbols = self.get_symbols()
        possible_gold = []
        for symbol in symbols:
            name = symbol.name.upper()
            if "XAU" in name or "GOLD" in name:
                possible_gold.append(symbol.name)
        return possible_gold
