from langchain_openrouter import ChatOpenRouter; 
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");

chat_history = [
    SystemMessage(content = 'You are helpful assistant'),
]

while True:
    user_input = input('You: ')
    if user_input == 'exit':
        break;

    chat_history.append(HumanMessage(content = user_input));
    response = model.invoke(chat_history)
    chat_history.append(AIMessage(content = response.content));
    print("AI :", response.content)

print("Chat History:", chat_history)