from langchain_core.tools import tool


@tool
def get_invoice(invoice_id: str) -> str:
    """Retrieve invoice details by ID."""
    return f"Invoice {invoice_id}: $99.00 due on 2024-08-01."


@tool
def apply_discount(account_id: str, discount_pct: int) -> str:
    """Apply a discount to a customer account."""
    return f"Applied {discount_pct}% discount to account {account_id}."
