from itertools import chain
from langchain_openrouter import ChatOpenRouter;
from langchain_core.prompts import PromptTemplate;
from langchain_core.output_parsers import StrOutputParser;
from langchain_core.runnables import RunnableParallel
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model="xiaomi/mimo-v2.5");

prompt1 = PromptTemplate(
    template = 'Generate a tweet about the {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template = 'Generate a linkedin post on the {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()
chain = RunnableParallel({
    'tweet': prompt1 | model | parser,
    'linkden': prompt2 | model | parser
});

result = chain.invoke({'topic': 'Angular Signals'});
print(result)

