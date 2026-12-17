from app.agent.state import AgentState
from langchain_core.messages import SystemMessage, HumanMessage
from app.schema.classification import QuestionClassifier
from app.llm.create_llm import llm
from rag.retriever import retriever


# ================================ Helper functions ===========================

def get_latest_question(state:AgentState):
    if not state["questions"]:
        raise ValueError("question not found , it may be empty")
    return state["questions"][-1]

def classify_questions(state:AgentState):
    question = get_latest_question(state)
    return_keywords = [
        "return",
        "refund",
        "exchange",
        "replace",
        "replacement",
    ]

    policy_keywords = [
        "policy",
        "company rules",
        "working hours",
        "leave",
        "attendance",
    ]

    if any(word in question for word in return_keywords):
        return {"category":"return"}

    if any(word in question for word in policy_keywords):
        return {"category":"policy"}
    
    return {"category":"general"}
# =======================================================================


classifier_llm = llm.with_structured_output(QuestionClassifier)
# Node - 1  
def classify_question(state:AgentState):
    recent_message = get_latest_question(state)
    prompt = [
        SystemMessage(content="classify users question into one of the allowed categories "),
        HumanMessage(content=recent_message)
    ]
    result = classifier_llm.invoke(prompt)
    return {"category":result.category}




# Node - 2
def retrieve_documents(state:AgentState):
    question = get_latest_question(state)
    docs = retriever.retriever(question)
    doc_text = [doc.page_content for doc in docs]
    return {"documents":doc_text}


    

# Node - 3
def generate_answer(state:AgentState):
    context ="\n\n".join(state["documents"])
    system_prompt=(
        "you are a helpfull assistance , answer the user's quesiton only using polic conext bellow , if asnwers is not in the context say you dont have an proper info. in friendly manner "
        f"policy context:\n{context}"
    )

    response= llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=get_latest_question(state))
    ])  
    return {"answer":str(response.text)}


# Node - 4
def general_answer(state:AgentState):
    system_prompt=(
    "You are a friendly, helpful assistant. Chat naturally with the user. "
    "Do not make up or answer company policy questions—if they ask about policies, "
    "let them know you can look that up if they ask a specific policy question."
    )
    response = llm.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=get_latest_question(state))

    ])
    return {"answer":str(response.text)}
    