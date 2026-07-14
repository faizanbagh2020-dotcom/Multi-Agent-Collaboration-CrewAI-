from crewai import Task
from agents import researcher, writer

research_task = Task(
    description="Research Artificial Intelligence and list 5 important facts.",
    expected_output="Five bullet points.",
    agent=researcher
)

writing_task = Task(
    description="Write a 200-word article using the research.",
    expected_output="A simple article.",
    agent=writer
)