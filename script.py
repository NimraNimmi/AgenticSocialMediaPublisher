import os
from crewai import Agent, Task, Crew, Process
from langchain_community.tools import DuckDuckGoSearchRun

# 1. Setup your OpenAI Key
os.environ["OPENAI_API_KEY"] = "your-openai-key-here"

# 2. Define the FREE Search Tool
search_tool = DuckDuckGoSearchRun()

# 3. Create the "Scout" Agent (Research)
scout = Agent(
  role='Viral Trend Scout',
  goal='Find the most viral Instagram topics in the {niche} niche for today.',
  backstory='You are an expert at spotting patterns. You find what people are saving and sharing right now using DuckDuckGo.',
  tools=[search_tool],
  verbose=True,
  allow_delegation=False
)

# 4. Create the "Architect" Agent (Creative)
architect = Agent(
  role='High-Retention Scriptwriter',
  goal='Create a 30-second Reel script with a powerful hook, value, and CTA.',
  backstory='You specialize in psychology-based hooks that stop the scroll in 0.5 seconds.',
  verbose=True
)

# 5. Define the Tasks
research_task = Task(
  description='Search for the top 3 trending topics or "pain points" in the {niche} niche today. Focus on things people would SAVE.',
  expected_output='A list of 3 trending topics with a brief explanation of why they are viral.',
  agent=scout
)

creative_task = Task(
  description='Pick the best topic from the research and write a Reel script. Include: 1. Visual Hook 2. Audio Hook 3. Script Body 4. On-screen text 5. Caption with 5 hashtags.',
  expected_output='A complete, ready-to-record Reel script.',
  agent=architect
)

# 6. Start the Crew
crew = Crew(
  agents=[scout, architect],
  tasks=[research_task, creative_task],
  process=Process.sequential
)

# KICKOFF! 
result = crew.kickoff(inputs={'niche': 'AI Productivity Tools'}) # Change your niche here
print(result)