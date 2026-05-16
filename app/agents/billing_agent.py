from langchain_openai import ChatOpenAI
from app.tools.memory_tools import get_memory, save_memory
from app.tools.crm_tools import get_customer_profile, log_interaction

llm = ChatOpenAI(model="gpt-4o-mini")


def billing_agent(state):
    query = state.get("translated_query") or state["query"]
    customer_id = state.get("customer_id", "guest")
    language = state.get("language", "en")

    profile = get_customer_profile(customer_id)
    memory = get_memory(customer_id)

    memory_context = "\n".join(memory) if memory else "No previous interactions."
    profile_context = f"Name: {profile.get('name')}, Plan: {profile.get('plan')}, Status: {profile.get('account_status')}"

    result = llm.invoke(
        f"""You are a billing support agent.

Customer profile: {profile_context}
Past interactions: {memory_context}
{"Respond in the customer's language: " + language if language != "en" else ""}

Help solve this billing issue in a personalized way:
{query}"""
    )

    response = result.content
    save_memory(customer_id, f"Billing: {query[:80]} → resolved")
    log_interaction(customer_id, "billing", response[:120])

    return {"response": response, "customer_profile": profile}
