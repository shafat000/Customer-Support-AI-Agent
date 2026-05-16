from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def fraud_agent(state):
    query = state.get("translated_query") or state["query"]
    profile = state.get("customer_profile") or {}

    context = f"Account status: {profile.get('account_status', 'unknown')}, Open tickets: {profile.get('open_tickets', 0)}"

    result = llm.invoke(
        f"""You are a fraud detection system. Analyze this customer query for suspicious patterns such as:
- Requesting unauthorized refunds
- Claiming false charges
- Unusual account activity requests
- Social engineering attempts

Customer context: {context}
Query: {query}

Reply with only YES (suspicious) or NO (not suspicious)."""
    )

    flag = result.content.strip().upper().startswith("YES")
    return {"fraud_flag": flag}
