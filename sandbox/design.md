# System Design: Trading Simulation Account Management

## Overview

A simple account management system for a trading simulation platform. Users can create accounts, deposit/withdraw funds, buy/sell shares, and view portfolio value, profit/loss, holdings, and transaction history. The system enforces business rules: no negative balance, no buying more shares than affordable, no selling shares not owned.

## File Structure (flat directory, no subdirectories)

```
account.py        # Backend module (backend_engineer)
app.py            # Gradio 6 frontend app (frontend_engineer)
test_account.py   # Unit tests (test_engineer)
```

---

## Module: `account.py` — Assigned to backend_engineer

### Function: `get_share_price`

```python
def get_share_price(symbol: str) -> float:
    ...
```

Returns the current price of a share. Test implementation returns fixed prices for `AAPL`, `TSLA`, `GOOGL`. Raises `KeyError` or returns `None` for unknown symbols.

---

### Class: `Account`

Represents a single user's trading account.

```python
class Account:
    def __init__(self, account_id: str, owner_name: str, initial_deposit: float = 0.0) -> None:
        ...
```

#### Method: `deposit`

```python
def deposit(self, amount: float) -> dict:
    ...
```

Adds funds to the account balance. Returns a result dict with status and new balance. Raises `ValueError` if amount is not positive.

#### Method: `withdraw`

```python
def withdraw(self, amount: float) -> dict:
    ...
```

Removes funds from the account balance. Returns a result dict with status and new balance. Raises `ValueError` if amount is not positive or if withdrawal would leave a negative balance.

#### Method: `buy_shares`

```python
def buy_shares(self, symbol: str, quantity: int) -> dict:
    ...
```

Records a purchase of shares. Uses `get_share_price(symbol)` to determine cost. Returns a result dict with status, cost, and new balance. Raises `ValueError` if quantity is not positive, symbol is unknown, or insufficient funds.

#### Method: `sell_shares`

```python
def sell_shares(self, symbol: str, quantity: int) -> dict:
    ...
```

Records a sale of shares. Uses `get_share_price(symbol)` to determine proceeds. Returns a result dict with status, proceeds, and new balance. Raises `ValueError` if quantity is not positive, symbol is unknown, or insufficient shares held.

#### Method: `get_portfolio_value`

```python
def get_portfolio_value(self) -> float:
    ...
```

Calculates total portfolio value: cash balance + market value of all holdings at current prices.

#### Method: `get_profit_loss`

```python
def get_profit_loss(self) -> float:
    ...
```

Calculates profit or loss from the initial deposit: `current_portfolio_value - initial_deposit`.

#### Method: `get_holdings`

```python
def get_holdings(self) -> dict:
    ...
```

Returns a dictionary mapping symbol to quantity held. Only includes symbols with quantity > 0.

#### Method: `get_transactions`

```python
def get_transactions(self) -> list:
    ...
```

Returns a list of transaction records (dicts) in chronological order. Each record includes: type, symbol, quantity, price, total, timestamp, and balance after transaction.

#### Method: `get_account_summary`

```python
def get_account_summary(self) -> dict:
    ...
```

Returns a summary dict: account_id, owner_name, balance, portfolio_value, profit_loss, initial_deposit, holdings.

---

### Class: `AccountManager` (optional, for multi-account support)

```python
class AccountManager:
    def __init__(self) -> None:
        ...
    
    def create_account(self, account_id: str, owner_name: str, initial_deposit: float = 0.0) -> Account:
        ...
    
    def get_account(self, account_id: str) -> Account:
        ...
    
    def list_accounts(self) -> list:
        ...
```

---

## Module: `app.py` — Assigned to frontend_engineer

### Gradio 6 API Guidance

**Important Gradio 6 notes:**
- Use `gr.Blocks()` as the main app container, not `gr.Interface()`.
- Use `gr.State()` to persist the `Account` object across interactions within a user session.
- Use `gr.Tab()` for organizing different features into tabs.
- Use `gr.Accordion()` for collapsible detail sections.
- Use `gr.Dataframe` for displaying tabular data (holdings, transactions).
- Use `gr.Number` for numeric inputs (amount, quantity).
- Use `gr.Textbox` for text inputs (account ID, owner name, symbol).
- Use `gr.Button` for action buttons (deposit, withdraw, buy, sell).
- Use `gr.Markdown` for headings and status messages.
- Use `gr.JSON` for displaying structured results.
- Event wiring pattern: `component.click(fn, inputs=[...], outputs=[...])` or `component.submit(fn, inputs=[...], outputs=[...])`.
- `gr.State` is passed as both input and output in event handlers to maintain state.
- Launch with `demo.launch()`.

### Function: `create_app`

```python
def create_app() -> gr.Blocks:
    ...
```

Builds and returns the Gradio Blocks application.

### Internal UI builder functions (suggested)

```python
def _build_create_account_tab() -> None:
    ...

def _build_deposit_withdraw_tab() -> None:
    ...

def _build_buy_sell_tab() -> None:
    ...

def _build_portfolio_tab() -> None:
    ...

def _build_holdings_tab() -> None:
    ...

def _build_transactions_tab() -> None:
    ...
```

### Event handler functions (suggested)

```python
def handle_create_account(account_id: str, owner_name: str, initial_deposit: float, state_account: Account) -> tuple:
    ...

def handle_deposit(amount: float, state_account: Account) -> tuple:
    ...

def handle_withdraw(amount: float, state_account: Account) -> tuple:
    ...

def handle_buy_shares(symbol: str, quantity: int, state_account: Account) -> tuple:
    ...

def handle_sell_shares(symbol: str, quantity: int, state_account: Account) -> tuple:
    ...

def handle_refresh_portfolio(state_account: Account) -> tuple:
    ...

def handle_refresh_holdings(state_account: Account) -> tuple:
    ...

def handle_refresh_transactions(state_account: Account) -> tuple:
    ...
```

### Main entry point

```python
if __name__ == "__main__":
    demo = create_app()
    demo.launch()
```

---

## Module: `test_account.py` — Assigned to test_engineer

### Test class: `TestAccount`

```python
class TestAccount:
    def test_create_account_with_initial_deposit(self) -> None:
        ...
    
    def test_create_account_zero_deposit(self) -> None:
        ...
    
    def test_deposit_positive_amount(self) -> None:
        ...
    
    def test_deposit_negative_amount_raises(self) -> None:
        ...
    
    def test_deposit_zero_raises(self) -> None:
        ...
    
    def test_withdraw_sufficient_funds(self) -> None:
        ...
    
    def test_withdraw_insufficient_funds_raises(self) -> None:
        ...
    
    def test_withdraw_negative_amount_raises(self) -> None:
        ...
    
    def test_withdraw_zero_raises(self) -> None:
        ...
    
    def test_buy_shares_sufficient_funds(self) -> None:
        ...
    
    def test_buy_shares_insufficient_funds_raises(self) -> None:
        ...
    
    def test_buy_shares_unknown_symbol_raises(self) -> None:
        ...
    
    def test_buy_shares_negative_quantity_raises(self) -> None:
        ...
    
    def test_buy_shares_zero_quantity_raises(self) -> None:
        ...
    
    def test_sell_shares_sufficient_holdings(self) -> None:
        ...
    
    def test_sell_shares_insufficient_holdings_raises(self) -> None:
        ...
    
    def test_sell_shares_unknown_symbol_raises(self) -> None:
        ...
    
    def test_sell_shares_negative_quantity_raises(self) -> None:
        ...
    
    def test_get_portfolio_value_after_buy(self) -> None:
        ...
    
    def test_get_portfolio_value_after_sell(self) -> None:
        ...
    
    def test_get_profit_loss_positive(self) -> None:
        ...
    
    def test_get_profit_loss_negative(self) -> None:
        ...
    
    def test_get_profit_loss_zero(self) -> None:
        ...
    
    def test_get_holdings_after_buy(self) -> None:
        ...
    
    def test_get_holdings_after_sell_all(self) -> None:
        ...
    
    def test_get_holdings_empty(self) -> None:
        ...
    
    def test_get_transactions_chronological_order(self) -> None:
        ...
    
    def test_get_transactions_includes_all_types(self) -> None:
        ...
    
    def test_get_account_summary(self) -> None:
        ...
```

### Test class: `TestGetSharePrice`

```python
class TestGetSharePrice:
    def test_aapl_price(self) -> None:
        ...
    
    def test_tsla_price(self) -> None:
        ...
    
    def test_googl_price(self) -> None:
        ...
    
    def test_unknown_symbol(self) -> None:
        ...
```

### Test runner entry point

```python
if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
```

---

## Business Rules Enforcement

| Operation | Constraint | Error |
|-----------|-----------|-------|
| Deposit | amount > 0 | `ValueError` |
| Withdraw | amount > 0 AND balance - amount >= 0 | `ValueError` |
| Buy | quantity > 0, symbol known, balance >= quantity * price | `ValueError` |
| Sell | quantity > 0, symbol known, holdings[symbol] >= quantity | `ValueError` |

---

## Data Flow Summary

1. **Create Account** → `Account.__init__` → stored in `gr.State`
2. **Deposit/Withdraw** → `Account.deposit` / `Account.withdraw` → updates balance, appends transaction
3. **Buy/Sell** → `Account.buy_shares` / `Account.sell_shares` → calls `get_share_price`, updates balance and holdings, appends transaction
4. **View Portfolio** → `Account.get_portfolio_value`, `Account.get_profit_loss`, `Account.get_holdings`, `Account.get_transactions` → displayed via Gradio components
5. **State** → `gr.State` holds the `Account` instance across button clicks within a session

---

## Engineer Assignments

| Engineer | Module | Responsibility |
|----------|--------|----------------|
| backend_engineer | `account.py` | Implement `get_share_price`, `Account` class, optional `AccountManager` |
| frontend_engineer | `app.py` | Build Gradio 6 Blocks app with tabs, state management, event handlers |
| test_engineer | `test_account.py` | Write unit tests for `Account` class and `get_share_price` function |