from itertools import chain
from langchain_openrouter import ChatOpenRouter;
from langchain_core.prompts import PromptTemplate;
from langchain_core.output_parsers import StrOutputParser;
from langchain_core.runnables import RunnableParallel, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model="xiaomi/mimo-v2.5");

prompt = PromptTemplate(
    template = 'Generate a joke on the {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template = 'Generate a explanation of the following {text}',
    input_variables=['text']
)

parser = StrOutputParser()
joke_generator_chain = prompt | model | parser
parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation':  prompt2 | model | parser
})
final_chain = joke_generator_chain | parallel_chain;
result = final_chain.invoke({'topic': 'Cricket'})
print(result);

