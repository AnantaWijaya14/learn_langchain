from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()
model = ChatGroq(model='openai/gpt-oss-120b')
agent = create_agent(model = model, checkpointer=InMemorySaver())

config = {'configurable': {'thread_id':'1'}}

response = agent.invoke({
    'messages': [HumanMessage(content="My favorite color is green")]}, config)

print(response['messages'][-1].content)

response = agent.invoke({
    'messages': [HumanMessage(content="What is my favorite color?")]}, config)

print(response['messages'][-1].content)