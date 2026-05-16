from typing import TypedDict, Optional


class CustomerState(TypedDict):
    # Core
    query: str
    intent: Optional[str]
    response: Optional[str]
    quality_score: Optional[str]

    # Voice
    audio_path: Optional[str]          # path to input audio file

    # Language
    language: Optional[str]            # detected language code e.g. "es", "fr"
    translated_query: Optional[str]    # English translation for internal processing

    # Sentiment
    sentiment: Optional[str]           # positive / neutral / negative

    # Fraud
    fraud_flag: Optional[bool]         # True if suspicious

    # Escalation
    escalate: Optional[bool]           # True if needs human agent

    # Memory & Personalization
    customer_id: Optional[str]
    customer_profile: Optional[dict]   # loaded from CRM
    memory: Optional[list]             # past interaction summaries
