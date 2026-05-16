from langchain_core.tools import tool


@tool
def reset_password(account_id: str) -> str:
    """Trigger a password reset for an account."""
    return f"Password reset email sent to account {account_id}."


@tool
def check_service_status(service: str) -> str:
    """Check the operational status of a service."""
    return f"Service '{service}' is currently operational."
