from typing import TypedDict
from langgraph.graph import StateGraph, START, END;
from langchain_openrouter import ChatOpenRouter;
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv;
load_dotenv()

model = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free");
parser = StrOutputParser()

# Define state
class BMIState(TypedDict):
    height: float;
    weight: float;
    bmi: float;
    category: str;

# create nodes/function
def calculate_bmi(state: BMIState) -> BMIState:
    height = state['height'];
    weight = state['weight'];
    height_cm = height / 100;
    bmi = round(weight / (height_cm ** 2))
    state['bmi'] = bmi;
    return state;

def bmi_category_label(state: BMIState) -> BMIState:
    bmi = state['bmi'];
    prompt = ChatPromptTemplate.from_messages([
        ('system', """You are a precise medical data extraction and categorization assistant. Your sole task is to analyze the user-provided Body Mass Index (BMI) and determine its exact weight classification based on standard CDC guidelines.

        ### Classification Rules (Adults):
        - Below 18.5: Underweight
        - 18.5 to 24.9: Healthy Weight
        - 25.0 to 29.9: Overweight
        - 30.0 to 34.9: Obesity (Class 1)
        - 35.0 to 39.9: Obesity (Class 2)
        - 40.0 and above: Obesity (Class 3)

        ### Output Format:
        Provide a concise, direct response. State the category clearly in bold. Do not include conversational filler. Give the output as per the Classification Rules (Adults)"""),
        ('human', f"Get the Obesity category on the given bmi: {bmi}")
    ]);
    llm_response_chain = prompt | model | parser
    llm_response = llm_response_chain.invoke({});
    print("llm_response", llm_response)
    state['category'] = llm_response
    return state;


# Define graph
graph = StateGraph(BMIState);
# add nodes
graph.add_node('calculate_bmi', calculate_bmi);
graph.add_node('bmi_category_label', bmi_category_label);

# add edges
graph.add_edge(START, 'calculate_bmi');
graph.add_edge('calculate_bmi', 'bmi_category_label');
graph.add_edge('bmi_category_label', END);

# compile graph
workflow = graph.compile()
# Execute graph  
initial_state = {'height': 170, 'weight': 66};
result = workflow.invoke(initial_state);
print(result)