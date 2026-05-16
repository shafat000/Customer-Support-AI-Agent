from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def escalation_agent(state):
    query = state.get("translated_query") or state["query"]
    sentiment = state.get("sentiment", "neutral")
    fraud_flag = state.get("fraud_flag", False)

    # Rule-based escalation triggers
    if fraud_flag or sentiment == "negative":
        escalate = True
    else:
        result = llm.invoke(
            f"""Does this customer query require a human agent? Consider urgency, complexity, and emotional distress.
Query: {query}
Reply only YES or NO."""
        )
        escalate = result.content.strip().upper().startswith("YES")

    if escalate:
        response = (
            "I understand your concern and I'm escalating this to a human agent right away. "
            "A specialist will contact you within 30 minutes. We apologize for any inconvenience."
        )
        return {"escalate": True, "response": response}

    return {"escalate": False}
