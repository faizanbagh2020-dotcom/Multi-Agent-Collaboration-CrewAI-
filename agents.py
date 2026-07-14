from dotenv import load_dotenv
load_dotenv()

import os
from crewai import Agent
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model=os.getenv("OPENAI_MODEL_NAME"),
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_API_BASE"),
)

researcher = Agent(
    role="Researcher",
    goal="Research Artificial Intelligence",
    backstory="Expert AI researcher",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

writer = Agent(
    role="Writer",
    goal="Write a simple article",
    backstory="Professional content writer",
    verbose=True,
    allow_delegation=False,
    llm=llm
)