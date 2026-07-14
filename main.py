from dotenv import load_dotenv

load_dotenv()

from crew import crew

print("Starting CrewAI...")

result = crew.kickoff()

print("\n========== RESULT ==========\n")
print(result)