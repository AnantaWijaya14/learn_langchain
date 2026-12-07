from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.tools import tool 
from langchain_groq import ChatGroq
from langchain.messages import HumanMessage
from tavily import TavilyClient
from typing import Dict, Any

load_dotenv()

tavily_client = TavilyClient()

@tool
def web_search(query: str)-> Dict[str, Any]:
    """tool for searching the web for information """
    print(f'We are doing some research on {query}')
    return tavily_client.search(query)


model = ChatGroq(model='openai/gpt-oss-120b')

agent = create_agent(model=model,
tools=[web_search])

response = agent.invoke(
    {'messages': [HumanMessage(content='Please give any news about crypto today, just three sentences')]})

print('This is AI last response: ')
print(response['messages'][-1].content)

print('------------ This is the details ------------')
print(response['messages'])