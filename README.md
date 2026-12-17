# LangGraph Conditional RAG Demo

A Retrieval-Augmented Generation (RAG) assistant built with **LangGraph**, **LangChain**, **Google Gemini**, **HuggingFace Embeddings**, and **ChromaDB**.

The agent classifies each incoming user question and routes it dynamically:
- **Policy / Return questions** are routed through the ChromaDB vector retriever and answered strictly from retrieved company documents.
- **General / Casual questions** bypass retrieval and are answered directly by the LLM.

---

## Architecture & Graph Flow

```mermaid
flowchart TD
    START([START]) --> classify["classify<br/>(classify_question)"]
    classify -->|"policy"| retrieve["retrieve<br/>(retrieve_documents)"]
    classify -->|"return"| retrieve
    classify -->|"general"| general_answer["general_answer<br/>(general_answer)"]
    retrieve --> policy_answer["policy_answer<br/>(generate_answer)"]
    policy_answer --> END([END])
    general_answer --> END
```

### How It Works
1. **`classify` (`classify_question`)**: Uses Gemini with Pydantic structured output (`QuestionClassifier`) to classify the user's question into `policy`, `return`, or `general`.
2. **Conditional Routing (`route_question`)**:
   - `policy` or `return` → routes to `retrieve`
   - `general` → routes to `general_answer`
3. **`retrieve` (`retrieve_documents`)**: Queries the local ChromaDB `policy_data` collection using `sentence-transformers/all-MiniLM-L6-v2` embeddings and returns the top `TOP_K` chunks.
4. **`policy_answer` (`generate_answer`)**: Generates a grounded response using only the retrieved policy context.
5. **`general_answer` (`general_answer`)**: Handles casual conversation without querying the vector store.

---

## Project Structure

```text
LangGraph_Demo/
├── app/
│   ├── agent/
│   │   ├── graph.py            # StateGraph definition, edges, and test runner
│   │   ├── nodes.py            # Graph nodes (classify, retrieve, policy_answer, general_answer)
│   │   └── state.py            # AgentState TypedDict definition
│   ├── llm/
│   │   └── create_llm.py       # ChatGoogleGenerativeAI initialization
│   └── schema/
│       └── classification.py   # QuestionClassifier Pydantic schema
├── core/
│   └── config.py               # Pydantic Settings loaded from .env
├── data/
│   └── documents/
│       └── company_policy.txt  # Sample company handbook & employee policies
├── rag/
│   ├── vectorstore/
│   │   └── chroma_store.py     # ChromaDB vector store builder
│   ├── chunker.py              # RecursiveCharacterTextSplitter
│   ├── embeddings.py           # HuggingFaceEmbeddings setup
│   ├── ingestion.py            # Document ingestion pipeline
│   ├── loader.py               # .txt, .md, and .pdf document loader
│   └── retriever.py            # Similarity search wrapper
├── storage/
│   └── chromadb/               # Persisted ChromaDB database
├── requirements.txt
└── .env
```

---

## Tech Stack

- **Orchestration**: `langgraph`
- **LLM**: Google Gemini (`gemini-3.5-flash-lite`) via `langchain-google-genai`
- **Embeddings**: `sentence-transformers/all-MiniLM-L6-v2` via `langchain-huggingface`
- **Vector Store**: ChromaDB (`langchain-chroma`)
- **Configuration**: `pydantic-settings` & `python-dotenv`

---

## Setup & Installation

### 1. Create and activate a virtual environment
```bash
python -m venv .venv
```

On Windows (PowerShell):
```powershell
.venv\Scripts\Activate.ps1
```

On macOS / Linux:
```bash
source .venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```
If setting up the ChromaDB + HuggingFace RAG pipeline in a fresh environment, also ensure the RAG packages are installed:
```bash
pip install langchain-chroma langchain-huggingface langchain-community langchain-text-splitters sentence-transformers pypdf chromadb
```

### 3. Configure environment variables
Create a `.env` file in the project root:
```env
API_KEY=your_google_gemini_api_key
```

Optional overrides (defaults defined in `core/config.py`):
```env
LLM_MODEL=gemini-3.5-flash-lite
EMBEDDINGS_MODEL=sentence-transformers/all-MiniLM-L6-v2
CHUNK_SIZE=600
CHUNK_OVERLAP=100
TOP_K=4
CHROMA_PERSISTENT_DIRECTORY=./storage/chromadb
```

---

## Usage

### 1. Ingest documents into ChromaDB
Place `.txt`, `.md`, or `.pdf` files in `data/documents/` (a sample `company_policy.txt` is already included), then run:
```bash
python -m rag.ingestion
```

### 2. Run the LangGraph agent
```bash
python -m app.agent.graph
```
