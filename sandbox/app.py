"""Gradio 6 frontend app for the trading simulation account management system."""

from account import Account
import gradio as gr

def create_app() -> gr.Blocks:
    """Build and return the Gradio Blocks application."""
    css = """
    .gradio-container { max-width: 800px; margin: auto; }
    .gr-button { background: #209dd7; color: white; border: none; }
    .gr-button:hover { background: #1a7fa8; }
    .header { color: #753991; text-align: center; }
    """

    with gr.Blocks(title="Trading Simulation", css=css) as demo:
        gr.Markdown("# Trading Simulation Dashboard", elem_classes="header")
        state_account = gr.State(value=None)

        with gr.Tabs():
            with gr.Tab("Account Setup"):
                _build_create_account_tab(state_account)
            with gr.Tab("Cash Flow"):
                _build_deposit_withdraw_tab(state_account)
            with gr.Tab("Trading"):
                _build_buy_sell_tab(state_account)
            with gr.Tab("Portfolio View"):
                _build_portfolio_tab(state_account)

    return demo

def _build_create_account_tab(state_account) -> None:
    with gr.Group():
        account_id = gr.Textbox(label="Account ID", placeholder="e.g. USER_01")
        owner_name = gr.Textbox(label="Owner Name", placeholder="e.g. Jane Doe")
        initial_deposit = gr.Number(value=1000.0, label="Initial Deposit")
        create_btn = gr.Button("Create New Account", variant="primary")
        status = gr.Markdown("Status: Ready")

        def handle_create_account(account_id, owner_name, initial_deposit):
            if not account_id or not owner_name:
                return "Error: Please provide ID and Name.", None
            try:
                acc = Account(account_id, owner_name, float(initial_deposit))
                return f"Account '{account_id}' created for {owner_name}!", acc
            except Exception as e:
                return f"Error: {e}", None

        create_btn.click(handle_create_account, inputs=[account_id, owner_name, initial_deposit], outputs=[status, state_account])

def _build_deposit_withdraw_tab(state_account) -> None:
    amount = gr.Number(value=0.0, label="Amount")
    status = gr.Markdown("Please create or select an account.")
    
    with gr.Row():
        dep_btn = gr.Button("Deposit")
        wit_btn = gr.Button("Withdraw")

    def handle_dep(amount, acc):
        if not acc: return "No account selected.", None
        try:
            acc.deposit(amount)
            return f"Success. New Balance: ${acc.balance:,.2f}", acc
        except Exception as e: return f"Error: {e}", acc

    def handle_wit(amount, acc):
        if not acc: return "No account selected.", None
        try:
            acc.withdraw(amount)
            return f"Success. New Balance: ${acc.balance:,.2f}", acc
        except Exception as e: return f"Error: {e}", acc

    dep_btn.click(handle_dep, [amount, state_account], [status, state_account])
    wit_btn.click(handle_wit, [amount, state_account], [status, state_account])

def _build_buy_sell_tab(state_account) -> None:
    symbol = gr.Dropdown(choices=["AAPL", "TSLA", "GOOGL"], label="Symbol")
    quantity = gr.Number(value=1, label="Quantity")
    status = gr.Markdown("")
    
    with gr.Row():
        buy_btn = gr.Button("Buy")
        sell_btn = gr.Button("Sell")

    def handle_buy(sym, qty, acc):
        if not acc: return "No account selected.", acc
        try:
            acc.buy_shares(sym, int(qty))
            return f"Bought {qty} {sym}. Balance: ${acc.balance:,.2f}", acc
        except Exception as e: return f"Error: {e}", acc

    def handle_sell(sym, qty, acc):
        if not acc: return "No account selected.", acc
        try:
            acc.sell_shares(sym, int(qty))
            return f"Sold {qty} {sym}. Balance: ${acc.balance:,.2f}", acc
        except Exception as e: return f"Error: {e}", acc

    buy_btn.click(handle_buy, [symbol, quantity, state_account], [status, state_account])
    sell_btn.click(handle_sell, [symbol, quantity, state_account], [status, state_account])

def _build_portfolio_tab(state_account) -> None:
    refresh_btn = gr.Button("Refresh View")
    summary = gr.JSON(label="Account Summary")
    txns = gr.Dataframe(label="Transaction History", headers=["Type", "Symbol", "Qty", "Price", "Total", "Balance"])

    def refresh(acc):
        if not acc: return {}, []
        s = acc.get_account_summary()
        t = acc.get_transactions()
        return s, [[x['type'], x['symbol'], x['quantity'], x['price'], x['total'], x['balance']] for x in t]

    refresh_btn.click(refresh, [state_account], [summary, txns])

if __name__ == "__main__":
    demo = create_app()
    demo.launch()
