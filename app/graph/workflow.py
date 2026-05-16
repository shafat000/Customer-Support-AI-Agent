from langgraph.graph import StateGraph, END

from app.state import CustomerState
from app.agents.language_agent import language_agent
from app.agents.sentiment_agent import sentiment_agent
from app.agents.fraud_agent import fraud_agent
from app.agents.escalation_agent import escalation_agent
from app.agents.intent_agent import detect_intent
from app.agents.billing_agent import billing_agent
from app.agents.tech_agent import tech_agent
from app.agents.shipping_agent import shipping_agent
from app.agents.quality_agent import quality_check


def intent_router(state):
    intent = state.get("intent", "shipping")
    if intent == "billing":
        return "billing"
    elif intent == "tech":
        return "tech"
    return "shipping"


def escalation_router(state):
    """After escalation check: skip specialist agents if escalating."""
    return "escalate" if state.get("escalate") else "intent"


workflow = StateGraph(CustomerState)

# Nodes
workflow.add_node("language",   language_agent)
workflow.add_node("sentiment",  sentiment_agent)
workflow.add_node("fraud",      fraud_agent)
workflow.add_node("escalation", escalation_agent)
workflow.add_node("intent",     detect_intent)
workflow.add_node("billing",    billing_agent)
workflow.add_node("tech",       tech_agent)
workflow.add_node("shipping",   shipping_agent)
workflow.add_node("quality",    quality_check)

# Entry: language → sentiment → fraud → escalation check
workflow.set_entry_point("language")
workflow.add_edge("language",  "sentiment")
workflow.add_edge("sentiment", "fraud")
workflow.add_edge("fraud",     "escalation")

# After escalation: either end (human takeover) or continue to intent routing
workflow.add_conditional_edges(
    "escalation",
    escalation_router,
    {"escalate": END, "intent": "intent"},
)

# Intent routing to specialist agents
workflow.add_conditional_edges(
    "intent",
    intent_router,
    {"billing": "billing", "tech": "tech", "shipping": "shipping"},
)

# All specialist agents → quality check → end
workflow.add_edge("billing",  "quality")
workflow.add_edge("tech",     "quality")
workflow.add_edge("shipping", "quality")
workflow.add_edge("quality",  END)

graph = workflow.compile()
