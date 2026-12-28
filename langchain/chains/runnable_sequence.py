from itertools import chain
from langchain_openrouter import ChatOpenRouter;
from langchain_core.prompts import PromptTemplate;
from langchain_core.output_parsers import StrOutputParser;
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model="xiaomi/mimo-v2.5");

prompt = PromptTemplate(
    template = 'Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()
chain = prompt | model | parser;
#chain = RunnableSequence(prompt, model,  parser)

result = chain.invoke({'topic': 'Jim Corbett'});
print(result)
print(chain.get_graph().print_ascii())

