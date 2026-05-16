from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini")


def quality_check(state):
    response = state["response"]

    prompt = f"""
    Check whether this support response is:
    - professional
    - accurate
    - concise
    
    Response:
    {response}
    
    Return:
    PASS or FAIL
    """

    result = llm.invoke(prompt)

    return {"quality_score": result.content}
