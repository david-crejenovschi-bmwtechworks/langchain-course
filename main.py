from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_tavily import TavilySearch
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
@tool
def search(query: str) -> str:
    """Searches the web for a query and returns the results."""
    print(f"Searching for: {query}")
    return "The capital of France is Paris."

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
tools = [search]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": [HumanMessage(content="What is the capital of France?")]})
    print(result)


if __name__ == "__main__":
    main()
