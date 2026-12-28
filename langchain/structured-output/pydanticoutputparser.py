from langchain_openrouter import ChatOpenRouter
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv
load_dotenv()

class Student(BaseModel):
    name: str = Field(description='Name of the student');
    age: int = Field(gt=18, description='Age of the student');
    city: str = Field(description='City of the student');
    state: str = Field(description='State of the student');
    country: str = Field(description='Country of the student');

model = ChatOpenRouter(model="xiaomi/mimo-v2.5");
parser = PydanticOutputParser(pydantic_object=Student)

template = PromptTemplate(
    template=(
        "Generate the name, age, city, state, and country of a fictional {place}.\n\n"
        "{format_instructions}"
    ),
    input_variables = ['place'],
    partial_variables={
        "format_instructions": parser.get_format_instructions()
    },
)
#prompt = template.invoke({'topic': 'Tiger'})
chain = template | model | parser
result = chain.invoke({'place': 'India'})
print(result)
