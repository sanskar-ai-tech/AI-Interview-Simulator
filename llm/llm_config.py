from langchain_groq import ChatGroq
import os

def get_llm():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is not set. Add it to the project .env file or set it "
            "in the environment, then restart the Django server."
        )

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        groq_api_key=api_key,
        temperature=0.3
    )

    return llm
