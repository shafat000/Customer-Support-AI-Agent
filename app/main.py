from dotenv import load_dotenv
load_dotenv()

from app.graph.workflow import graph
from app.tools.voice_tools import speech_to_text, text_to_speech


def run_text(query: str, customer_id: str = "C001"):
    result = graph.invoke({"query": query, "customer_id": customer_id})
    print(f"Language   : {result.get('language')}")
    print(f"Sentiment  : {result.get('sentiment')}")
    print(f"Fraud Flag : {result.get('fraud_flag')}")
    print(f"Escalated  : {result.get('escalate')}")
    print(f"Intent     : {result.get('intent')}")
    print(f"Response   : {result.get('response')}")
    print(f"Quality    : {result.get('quality_score')}")
    return result


def run_voice(audio_path: str, customer_id: str = "C001"):
    query = speech_to_text(audio_path)
    print(f"Transcribed: {query}")
    result = run_text(query, customer_id)
    if result.get("response"):
        out = text_to_speech(result["response"])
        print(f"Audio saved: {out}")
    return result


if __name__ == "__main__":
    # Text example
    run_text("My payment failed but money got deducted", customer_id="C001")

    # Voice example — uncomment and provide a real audio file
    # run_voice("customer_query.mp3", customer_id="C001")
