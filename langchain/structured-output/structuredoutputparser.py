from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_classic.output_parsers import StructuredOutputParser, ResponseSchema;
from dotenv import load_dotenv
load_dotenv()

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");

schema = [
    ResponseSchema(name = 'fact_1', description='Fact 1 about topic'),
    ResponseSchema(name = 'fact_2', description='Fact 2 about topic'),
    ResponseSchema(name = 'fact_3', description='Fact 3 about topic'),
    ResponseSchema(name = 'fact_4', description='Fact 4 about topic'),
    ResponseSchema(name = 'fact_5', description='Fact 5 about topic')
];
parser = StructuredOutputParser.from_response_schemas(schema);
template = PromptTemplate(
    template=(
        "Give me five factual statements about {topic}.\n\n"
        "{format_instructions}"
    ),
    input_variables = ['topic'],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    },
)
#prompt = template.invoke({'topic': 'Tiger'})
chain = template | model | parser
result = chain.invoke({'topic': 'Tiger'})
print(result)
