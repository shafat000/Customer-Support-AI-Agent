from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def detect_intent(state):
    query = state.get("translated_query") or state["query"]

    result = llm.invoke(
        f"Detect the intent of this customer query. Only return one: billing, tech, or shipping.\n\nQuery: {query}"
    )
    return {"intent": result.content.strip().lower()}
