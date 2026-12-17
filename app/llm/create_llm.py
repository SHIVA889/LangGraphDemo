from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()

def get_llm(model_name="gemini-3.5-flash-lite"):
    return ChatGoogleGenerativeAI(
        api_key = os.getenv("API_KEY"),
        model =model_name
    )


# creating a reusable instance
llm = get_llm()


    