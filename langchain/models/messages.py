from email import message
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openrouter import ChatOpenRouter

from dotenv import load_dotenv;

load_dotenv()

messages = [
    SystemMessage(content = 'You are helpful assistant'),
    HumanMessage(content = 'Tell me about Langchain')
]

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");
response  = model.invoke(messages);
messages.append(AIMessage(content=response.content))


print(messages)