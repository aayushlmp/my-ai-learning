from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()

# Use any of the verified repo_ids listed above
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.2-3B-Instruct",
    task="text-generation",
    max_new_tokens=512,
)

model = ChatHuggingFace(llm=llm)

response = model.invoke("What is the capital of France?")
print(response.content)