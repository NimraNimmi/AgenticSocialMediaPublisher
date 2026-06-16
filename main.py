import os
from crewai import Agent, Task, Crew, LLM
from langchain_community.tools import DuckDuckGoSearchRun

# Use Gemini 2.5 Flash-Lite (Free & Fast)
gemini_llm = LLM(
    model="gemini/gemini-2.5-flash-lite",
    api_key="YOUR_GEMINI_FREE_KEY",
    temperature=0.6
)

search_tool = DuckDuckGoSearchRun()

# Agent 1: The B2B Tech Scout
scout = Agent(
    role='Software Industry Analyst',
    goal='Find a specific manual task in {niche} that AI can automate in under 5 minutes.',
    backstory='You look for "Quick Wins" that show business owners the power of software automation.',
    tools=[search_tool],
    llm=gemini_llm,
    verbose=True
)

# Agent 2: The SaaS Copywriter
writer = Agent(
    role='SaaS Marketing Expert',
    goal='Write a high-converting Instagram Caption and a "Carousel Slide" plan.',
    backstory='You focus on ROI, time saved, and "How-To" value. You avoid fluff.',
    llm=gemini_llm,
    verbose=True
)

# Tasks
research_task = Task(
    description='Find a trending software "hack" or automation use-case (e.g., AI for invoice sorting or CRM cleanup) relevant to {niche}.',
    expected_output='A summary of the problem and the AI software solution.',
    agent=scout
)

content_task = Task(
    description='''Create a 5-slide Carousel Plan:
                  Slide 1: The "Hook" (A big problem software solves)
                  Slide 2: The "Process" (Step-by-step automation)
                  Slide 3: The "Result" (Hours saved/Money earned)
                  Slide 4: Your Software/Service pitch
                  Slide 5: Call to Action (DM for a demo)
                  Also, provide a professional caption.''',
    expected_output='A detailed 5-slide content plan and caption.',
    agent=writer,
    output_file='latest_instagram_post.md' 
)
# ... (rest of your agent code)

# content_task = Task(
#     description='''Create a 5-slide Carousel Plan for my software company...''',
#     expected_output='A detailed 5-slide content plan and caption.',
#     agent=writer,
#     # THIS LINE SAVES THE POST AUTOMATICALLY
#     output_file='latest_instagram_post.md' 
# )

# When you run crew.kickoff(), 
# a file named 'latest_instagram_post.md' will appear in your folder.


crew = Crew(agents=[scout, writer], tasks=[research_task, content_task])
result = crew.kickoff(inputs={'niche': 'AI-driven Customer Support for E-commerce'})

print(result)