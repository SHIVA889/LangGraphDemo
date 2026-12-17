from langgraph.graph import StateGraph, START, END
from app.agent.state import AgentState
from app.agent.nodes import classify_question, retrieve_documents,general_answer, generate_answer, classify_questions


def route_question(state:AgentState):
    return state["category"]

def build_agent(checkpointer=None):
    builder = StateGraph(AgentState)

    # register nodes
    builder.add_node("classify",classify_question)
    builder.add_node("retrieve", retrieve_documents)
    builder.add_node("policy_answer", generate_answer)
    builder.add_node("general_answer",general_answer)

    # Define edges
    builder.add_edge(START, "classify")
    builder.add_conditional_edges(
        "classify",
        route_question,

        {
            "policy":"retrieve",
            "return":"retrieve",
            "general":"general_answer"
        }
    )
    builder.add_edge("retrieve", "policy_answer")
    builder.add_edge("policy_answer", END)
    builder.add_edge("general_answer", END)

    return builder.compile(checkpointer=checkpointer)
