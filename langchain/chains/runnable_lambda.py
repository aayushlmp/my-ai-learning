from itertools import chain
from langchain_openrouter import ChatOpenRouter;
from langchain_core.prompts import PromptTemplate;
from langchain_core.output_parsers import StrOutputParser;
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from dotenv import load_dotenv

load_dotenv()

def word_count(text: str):
    return len(text.split());


model = ChatOpenRouter(model="xiaomi/mimo-v2.5");

prompt = PromptTemplate(
    template = 'Generate a joke about the {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()
joke_generator_chain = prompt | model | parser;

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count':  RunnableLambda(word_count)
})
final_chain = joke_generator_chain | parallel_chain;
result = final_chain.invoke({'topic': 'AI'})
final_result = """{} \n word count - {}""".format(result['joke'], result['word_count'])

print(final_result)

