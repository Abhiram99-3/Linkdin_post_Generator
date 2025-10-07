from langchain_groq import ChatGroq
def get_llm(api_key):
    return ChatGroq(api_key=api_key, model_name="llama-3.1-8b-instant")






