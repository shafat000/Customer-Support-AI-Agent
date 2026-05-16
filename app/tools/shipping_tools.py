from langchain_core.tools import tool


@tool
def track_shipment(tracking_number: str) -> str:
    """Track a shipment by tracking number."""
    return f"Shipment {tracking_number} is in transit, expected delivery: 2024-08-05."


@tool
def cancel_shipment(tracking_number: str) -> str:
    """Cancel a shipment."""
    return f"Shipment {tracking_number} has been cancelled."
