"""Backend module for the trading simulation account management system."""

import time

# Fixed share prices for the simulation symbols.
SHARE_PRICES = {
    "AAPL": 150.0,
    "TSLA": 250.0,
    "GOOGL": 3000.0,
}


def get_share_price(symbol: str) -> float:
    """Return the current price of a share.

    Raises KeyError for unknown symbols.
    """
    if symbol not in SHARE_PRICES:
        raise KeyError(f"Unknown symbol: {symbol}")
    return SHARE_PRICES[symbol]


class Account:
    """Represents a single user's trading account."""

    def __init__(self, account_id: str, owner_name: str, initial_deposit: float = 0.0) -> None:
        if initial_deposit < 0:
            raise ValueError("initial_deposit must be non-negative")
        self.account_id = account_id
        self.owner_name = owner_name
        self.initial_deposit = float(initial_deposit)
        self.balance = float(initial_deposit)
        self.holdings = {}  # symbol -> quantity
        self.transactions = []
        self._timestamp = time.time()

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _record_transaction(self, txn_type: str, symbol: str, quantity: int,
                            price: float, total: float) -> None:
        self.transactions.append({
            "type": txn_type,
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "total": total,
            "timestamp": time.time(),
            "balance": self.balance,
        })

    # ------------------------------------------------------------------
    # Deposits / withdrawals
    # ------------------------------------------------------------------

    def deposit(self, amount: float) -> dict:
        if amount is None or amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        self._record_transaction("deposit", None, 0, 0.0, amount)
        return {"status": "success", "new_balance": self.balance}

    def withdraw(self, amount: float) -> dict:
        if amount is None or amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds for withdrawal")
        self.balance -= amount
        self._record_transaction("withdraw", None, 0, 0.0, -amount)
        return {"status": "success", "new_balance": self.balance}

    # ------------------------------------------------------------------
    # Trades
    # ------------------------------------------------------------------

    def buy_shares(self, symbol: str, quantity: int) -> dict:
        if quantity is None or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if symbol not in SHARE_PRICES:
            raise KeyError(f"Unknown symbol: {symbol}")
        price = get_share_price(symbol)
        cost = price * quantity
        if self.balance < cost:
            raise ValueError("Insufficient funds for purchase")
        self.balance -= cost
        self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
        self._record_transaction("buy", symbol, quantity, price, cost)
        return {"status": "success", "cost": cost, "new_balance": self.balance}

    def sell_shares(self, symbol: str, quantity: int) -> dict:
        if quantity is None or quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if symbol not in SHARE_PRICES:
            raise KeyError(f"Unknown symbol: {symbol}")
        if self.holdings.get(symbol, 0) < quantity:
            raise ValueError("Insufficient shares held for sale")
        price = get_share_price(symbol)
        proceeds = price * quantity
        self.balance += proceeds
        self.holdings[symbol] -= quantity
        if self.holdings[symbol] <= 0:
            self.holdings.pop(symbol, None)
        self._record_transaction("sell", symbol, quantity, price, proceeds)
        return {"status": "success", "proceeds": proceeds, "new_balance": self.balance}

    # ------------------------------------------------------------------
    # Reporting
    # ------------------------------------------------------------------

    def get_portfolio_value(self) -> float:
        total = self.balance
        for symbol, quantity in self.holdings.items():
            if quantity > 0:
                total += get_share_price(symbol) * quantity
        return total

    def get_profit_loss(self) -> float:
        return self.get_portfolio_value() - self.initial_deposit

    def get_holdings(self) -> dict:
        return {symbol: qty for symbol, qty in self.holdings.items() if qty > 0}

    def get_transactions(self) -> list:
        return list(self.transactions)

    def get_account_summary(self) -> dict:
        return {
            "account_id": self.account_id,
            "owner_name": self.owner_name,
            "balance": self.balance,
            "portfolio_value": self.get_portfolio_value(),
            "profit_loss": self.get_profit_loss(),
            "initial_deposit": self.initial_deposit,
            "holdings": self.get_holdings(),
        }


class AccountManager:
    """Multi-account support."""

    def __init__(self) -> None:
        self._accounts = {}

    def create_account(self, account_id: str, owner_name: str, initial_deposit: float = 0.0) -> Account:
        if account_id in self._accounts:
            raise ValueError(f"Account already exists: {account_id}")
        account = Account(account_id, owner_name, initial_deposit)
        self._accounts[account_id] = account
        return account

    def get_account(self, account_id: str) -> Account:
        if account_id not in self._accounts:
            raise KeyError(f"Account not found: {account_id}")
        return self._accounts[account_id]

    def list_accounts(self) -> list:
        return list(self._accounts.values())
