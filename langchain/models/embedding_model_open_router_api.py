from langchain_openrouter import ChatOpenRouter; 
from langchain_openrouter import OpenRouterEmbeddings
from dotenv import load_dotenv
load_dotenv()

embeddings = OpenRouterEmbeddings(model="qwen/qwen3-embedding-8b");

vector = embeddings.embed_query("What is the capital of France?")
print(vector)