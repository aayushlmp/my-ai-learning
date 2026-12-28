from langchain_openrouter import ChatOpenRouter; 
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");

response = model.invoke("What is the capital of France?")
print(response.content)