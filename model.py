from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import SecretStr
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFacePipeline , ChatHuggingFace

load_dotenv()

model = ChatOpenAI(model="default", api_key=SecretStr(os.environ["LLM7_API_KEY"]), base_url="https://api.llm7.io/v1")
g_model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=SecretStr(os.environ["GOOGLE_GENAI_KEY"]))

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-3B-Instruct",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 256,
        "temperature": 0.7,
        "do_sample": True,
        "return_full_text": False,  # Ensures the output doesn't repeat your prompt
    },
    # device=0 uses your first GPU; use device=-1 (or omit) for CPU
    device=0,
)

local_model = ChatHuggingFace(llm=llm)
