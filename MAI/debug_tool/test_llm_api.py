import os
from dotenv import load_dotenv
load_dotenv()

# Try a simple API call using ChatOpenAI from langchain_openai
def test_llm_api():
    try:
        from langchain_openai import ChatOpenAI
    except ImportError:
        print("Please install langchain-openai: pip install langchain-openai")
        return

    base_url = os.getenv("LLM_BASE_URL")
    api_key = os.getenv("LLM_API_KEY")
    model_name = os.getenv("LLM_MODEL_NAME", "gpt-3.5-turbo")

    if not base_url or not api_key:
        print("Please set LLM_BASE_URL and LLM_API_KEY in .env or environment variables")
        return

    llm = ChatOpenAI(
        base_url=base_url,
        api_key=api_key,
        model=model_name,
        temperature=0.0,
    )

    try:
        resp = llm.invoke([{"role": "user", "content": "Hello, testing if you're available."}])
        print("LLM API call succeeded, response:")
        print(resp)
    except Exception as e:
        print("LLM API call failed:", e)

if __name__ == "__main__":
    test_llm_api()
