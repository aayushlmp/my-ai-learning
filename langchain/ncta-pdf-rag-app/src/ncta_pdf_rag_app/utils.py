from langchain_openrouter import ChatOpenRouter;
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv
load_dotenv()

def get_openai_embeddings_model():
    embeddings = OpenAIEmbeddings(
        model="openai/text-embedding-3-small",  # Specify the OpenRouter model path
        openai_api_base="https://openrouter.ai/api/v1",
        openai_api_key=os.environ.get("OPENROUTER_API_KEY"),

    )
    return embeddings;

def get_open_router_model():
    return ChatOpenRouter(
        model="xiaomi/mimo-v2.5",
        max_tokens=2048,
        temperature=0,
    )