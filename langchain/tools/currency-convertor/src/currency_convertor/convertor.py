from langchain_openrouter import ChatOpenRouter;
from dotenv import load_dotenv;
from tools import fetch_conversion_factor, convert;
from langchain_core.messages import HumanMessage, ToolMessage;
load_dotenv()

llm = ChatOpenRouter(
    model="xiaomi/mimo-v2.5",
    max_tokens=2048,
    temperature=0,
)
llm_with_tools = llm.bind_tools([fetch_conversion_factor, convert])
messages = [HumanMessage("'What is the conversion factor between USD and INR, and based on that can you convert 10 USD to INR'")];
ai_message = llm_with_tools.invoke(messages)
messages.append(ai_message)

conversion_rate = None;
for tool_call in ai_message.tool_calls:
    if(tool_call['name'] == 'fetch_conversion_factor'):
        conversion_tool_output = fetch_conversion_factor.invoke(tool_call["args"])
        # fetch this conversion rate
        conversion_rate = conversion_tool_output.get("conversion_rate")
        # append this tool message to messages list
        messages.append(ToolMessage(content=str(conversion_tool_output), tool_call_id=tool_call["id"]))

ai_message_2 = llm_with_tools.invoke(messages)
messages.append(ai_message_2)

for tool_call in ai_message_2.tool_calls:
    if tool_call['name'] == 'convert':
        # fetch the current arg
        tool_call['args']['conversion_rate'] = conversion_rate
        tool_output = convert.invoke(tool_call["args"])
        messages.append(ToolMessage(content=str(tool_output), tool_call_id=tool_call["id"]))

result = llm_with_tools.invoke(messages);
print(result.content)