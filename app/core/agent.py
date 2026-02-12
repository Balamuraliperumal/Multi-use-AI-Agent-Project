import os
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import AIMessage,SystemMessage
from app.config.settings import settings
from dotenv import load_dotenv

load_dotenv()
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")


def agent_response(model_name,query,allow_search,system_prompt):

    llm = ChatGroq(model=model_name, api_key=settings.GROQ_API_KEY)

    tools = [TavilySearchResults(max_results=2)] if allow_search else []

    agent = create_react_agent(
        model=llm,
        tools=tools,
        prompt=SystemMessage(system_prompt)
    )

    state = {"messages":query}

    response = agent.invoke(state)

    messages = response.get("messages")

    agent_messages = [message.content for message in messages if isinstance(message, AIMessage)]

    return agent_messages[-1]
