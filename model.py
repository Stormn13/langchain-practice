from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import SecretStr
import os
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()

model = ChatOpenAI(model="default", api_key=SecretStr(os.environ["LLM7_API_KEY"]), base_url="https://api.llm7.io/v1")
g_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=SecretStr(os.environ["GOOGLE_GENAI_KEY"]))