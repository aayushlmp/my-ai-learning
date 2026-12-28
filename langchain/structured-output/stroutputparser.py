from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser;
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");

# 1. prompt -> detailed Report
template_one = PromptTemplate(
    template= 'Write a detailed report on {topic}',
    input_variables=['topic']
)
# 2. prompt -> Summary in 5 lines
template_two = PromptTemplate(
    template= 'Write a 5 lines summary on the following text. /n {text}',
    input_variables=['text']
)
# prompt_one = template_one.invoke({'topic': 'IPL'});
# result_one = model.invoke(prompt_one);
# result = template_two.invoke({'text': result_one.content});
parser = StrOutputParser();
chain = template_one | model | parser | template_two | model | parser
result = chain.invoke({'topic': 'IPL'})
print(type(result))