# Install necessary libraries
#pip install crewai crewai_tools langchain langchain_community langchain_openai langchain-google-genai

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from crewai import Agent, Task, Crew, Tool
from langchain_core.messages import HumanMessage

# Set your Google API Key directly (for testing purposes, remember to use Colab secrets for production)
os.environ['GOOGLE_API_KEY'] = 'AIzaSyBlyi3XdJxPyDNhQ6D_-K5JbRQ8AQFMRzo'

# Initialize the Gemini LLM
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0, google_api_key=os.environ.get('GOOGLE_API_KEY'))

# Test the LLM initialization
try:
    response = llm.invoke([HumanMessage(content="Hello, how are you?")])
    print("LLM Test Response:", response.content)
except Exception as e:
    print(f"Error testing LLM: {e}")

# Define a dummy tool
def dummy_tool_function(query: str) -> str:
    """A dummy tool that always returns a fixed response."""
    return f"You asked: {query}. This is a dummy response from a dummy tool that is using the Gemini LLM."

web_search_tool = Tool(
    name="Dummy Web Search Tool",
    func=dummy_tool_function,
    description="A dummy tool that always returns a fixed response for any query."
)

# Create Agents
researcher = Agent(
    role='Market Research Analyst',
    goal='Provide up-to-date market analysis of the AI industry',
    backstory='An expert analyst with a keen eye for market trends.',
    tools=[web_search_tool],
    llm=llm, # Explicitly pass the Gemini LLM
    verbose=True
)

writer = Agent(
    role='Content Writer',
    goal='Craft engaging blog posts about the AI industry',
    backstory='A skilled writer with a passion for technology.',
    tools=[],  # No tools needed; writes based on research summary
    llm=llm, # Explicitly pass the Gemini LLM
    verbose=True
)

# Define Tasks
research = Task(
    description='Search the web for the latest AI trends and provide a summarized report.',
    expected_output='A summary of the top 3 trending developments in AI with insights on their impact.',
    agent=researcher
)

write = Task(
    description='Write an engaging blog post about the AI industry based on the research analyst’s summary.',
    expected_output='A well-structured, 4-paragraph blog post in markdown format with simple, engaging content.',
    agent=writer,
    output_file='blog-posts/new_post.md'  # Saves blog post in 'blog-posts' directory
)

# Assemble the Crew
crew = Crew(
    agents=[researcher, writer],
    tasks=[research, write],
    verbose=True,
    planning=True  # Enable AI planning feature
)

# Execute the Tasks
print("Kicking off the CrewAI process ")
crew.kickoff()
