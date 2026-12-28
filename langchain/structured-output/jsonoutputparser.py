from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate, prompt
from langchain_core.output_parsers import JsonOutputParser;
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");

parser = JsonOutputParser();
# 1. prompt -> detailed Report
template = PromptTemplate(
    template= 'Give me the name, age and city of a fictional person \n {format_instruction}',
    input_variables = [],
    partial_variables = {'format_instruction': parser.get_format_instructions()}
)
#without using chain
# prompt = template.format()
# response = model.invoke(prompt);
# result = parser.parse(response.content)

#using chain
chain = template | model | parser;
result = chain.invoke({})
print(result)