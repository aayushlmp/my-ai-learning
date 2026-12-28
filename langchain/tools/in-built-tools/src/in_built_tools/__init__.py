from langchain_openrouter import ChatOpenRouter;
from langchain_community.tools import DuckDuckGoSearchRun
from dotenv import load_dotenv;
load_dotenv()

llm = ChatOpenRouter(model="nvidia/nemotron-3-ultra-550b-a55b:free")
search_tool = DuckDuckGoSearchRun()

def get_top_news():
    """Get the latest 20 news"""
    result = search_tool.invoke("Get top 20 news in India for today");
    print(result)

def main() -> None:
    print("Hello from in-built-tools!")
    get_top_news();
