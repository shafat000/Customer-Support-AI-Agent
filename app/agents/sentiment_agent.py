from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def sentiment_agent(state):
    query = state.get("translated_query") or state["query"]

    result = llm.invoke(
        f"Analyze the sentiment of this customer message. Return only one word: positive, neutral, or negative.\n\nMessage: {query}"
    )
    return {"sentiment": result.content.strip().lower()}
