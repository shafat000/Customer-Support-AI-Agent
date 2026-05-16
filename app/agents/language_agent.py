from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def language_agent(state):
    query = state["query"]

    detect_result = llm.invoke(
        f"Detect the language of this text. Return only the ISO 639-1 language code (e.g. en, es, fr, de, ar). Text: {query}"
    )
    language = detect_result.content.strip().lower()

    if language == "en":
        return {"language": language, "translated_query": query}

    translated = llm.invoke(
        f"Translate the following text to English. Return only the translation.\n\nText: {query}"
    )
    return {"language": language, "translated_query": translated.content.strip()}
