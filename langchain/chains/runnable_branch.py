from itertools import chain
from langchain_openrouter import ChatOpenRouter;
from langchain_core.prompts import PromptTemplate;
from langchain_core.output_parsers import StrOutputParser;
from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenRouter(model="xiaomi/mimo-v2.5");

prompt = PromptTemplate(
    template = 'Write an detailed report on the {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template = 'Summarize of the following {text}',
    input_variables=['text']
)

parser = StrOutputParser();

report_generator_chain = prompt | model | parser

branch_chain = RunnableBranch(
    (lambda report: len(report.split()) > 300, prompt2 | model | parser),
    RunnablePassthrough()
)
final_chain = report_generator_chain | branch_chain;

result = final_chain.invoke({'topic': 'Cricket'})
print(result)

