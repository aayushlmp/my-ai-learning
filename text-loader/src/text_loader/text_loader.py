import os
from langchain_community.document_loaders import TextLoader;
from langchain_openai import ChatOpenAI;
from langchain_core.output_parsers import StrOutputParser;
from langchain_core.prompts import PromptTemplate;
from dotenv import load_dotenv;
load_dotenv();
model = ChatOpenAI(
    model="xiaomi/mimo-v2.5",
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
)
parser = StrOutputParser()
prompt = PromptTemplate(
    template="Write a summary of the following text: \n\n {text}",
    input_variables=["text"]
)
chain = prompt | model | parser

def load_text_file():
    loader = TextLoader('sample_docs/global_earth_environment.txt')
    docs = loader.load()
    return docs;

docs = load_text_file()
result = chain.invoke({"text": docs[0].page_content})
print(result)