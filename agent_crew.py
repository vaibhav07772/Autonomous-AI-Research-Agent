import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool, ScrapeWebsiteTool
from dotenv import load_dotenv

load_dotenv(override=True)  # Purani system ENV override karne ke liye

# ---------- Groq LLM Setup ----------
llm = LLM(
    model=os.getenv("OPENAI_MODEL_NAME", "llama-3.3-70b-versatile"),
    base_url=os.getenv("OPENAI_BASE_URL", "https://api.groq.com/openai/v1"),
    api_key=os.getenv("OPENAI_API_KEY") or os.getenv("GROQ_API_KEY")
)

# ---------- Tools ----------
search_tool = SerperDevTool()
scrape_tool = ScrapeWebsiteTool()

# ---------- 1. Researcher Agent (Function Calling DISABLE kiya) ----------
researcher = Agent(
    role="Senior Research Analyst",
    goal="Uncover the latest and most comprehensive information on {topic}",
    backstory="""You are an expert research analyst with 10+ years of experience.
    You know how to find the most relevant, credible, and up-to-date information
    from multiple sources. You synthesize complex information into clear insights.""",
    tools=[search_tool, scrape_tool],
    llm=llm,
    function_calling_llm=None,  # <-- GROQ KE LIYE YE LINE ZAROORI HAI! Native function calling band karta hai.
    verbose=True,
    allow_delegation=False,
)

# ---------- 2. Writer Agent ----------
writer = Agent(
    role="Content Writer & Storyteller",
    goal="Transform research findings into compelling, well-structured content",
    backstory="""You are a professional content writer who specializes in
    turning complex research into engaging, readable content. You have a
    talent for storytelling and making technical topics accessible.""",
    llm=llm,
    function_calling_llm=None,  # <-- GROQ KE LIYE YE LINE ZAROORI HAI!
    verbose=True,
    allow_delegation=False,
)

# ---------- 3. Critic Agent ----------
critic = Agent(
    role="Senior Editor & Content Reviewer",
    goal="Review content for accuracy, clarity, and quality, and suggest improvements",
    backstory="""You are a senior editor with a keen eye for detail.
    You review content for factual accuracy, logical flow, grammar, and
    overall quality. You provide constructive feedback.""",
    llm=llm,
    function_calling_llm=None,  # <-- GROQ KE LIYE YE LINE ZAROORI HAI!
    verbose=True,
    allow_delegation=True,
)

# ---------- Tasks ----------
research_task = Task(
    description="""Conduct comprehensive research on: {topic}
    
    Find information about:
    1. Latest developments and trends
    2. Key statistics and data
    3. Expert opinions and analysis
    4. Real-world applications and case studies
    
    Compile your findings into a detailed research report.""",
    expected_output="A comprehensive research report with key findings, statistics, and sources",
    agent=researcher,
)

writing_task = Task(
    description="""Based on the research report, write a high-quality article on: {topic}
    
    The article should:
    1. Have a compelling title and introduction
    2. Be well-structured with clear headings
    3. Include key insights from the research
    4. Be engaging and easy to read
    5. Be approximately 500-700 words""",
    expected_output="A complete, well-written article of 500-700 words",
    agent=writer,
    context=[research_task],
)

review_task = Task(
    description="""Review the article and provide feedback:
    
    1. Check for factual accuracy
    2. Evaluate clarity and readability
    3. Suggest improvements for structure and flow
    4. Check grammar and style
    5. If needed, request revisions""",
    expected_output="Detailed review feedback with specific improvement suggestions",
    agent=critic,
    context=[writing_task],
)

improve_task = Task(
    description="""Based on the critic's feedback, revise and improve the article.
    Address all the suggestions and produce the final polished version.""",
    expected_output="The final, polished article incorporating all feedback",
    agent=writer,
    context=[review_task],
)

# ---------- Crew ----------
crew = Crew(
    agents=[researcher, writer, critic],
    tasks=[research_task, writing_task, review_task, improve_task],
    process=Process.sequential,
    verbose=True,
)

# ---------- Run ----------
if __name__ == "__main__":
    topic = input("Enter topic to research: ")
    result = crew.kickoff(inputs={"topic": topic})
    print("\n" + "="*60)
    print("🎉 FINAL POLISHED ARTICLE")
    print("="*60)
    print(result)