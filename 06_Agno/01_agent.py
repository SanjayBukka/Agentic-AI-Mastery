from agno.agent import Agent

#define Agno Agent
from agno.models.ollama import Ollama

agno_agent = Agent(
    model=Ollama(id="llama3.2", host="http://localhost:11434"),
    description="Agno Q&A agent",
    markdown=False
)

agno_agent.print_response("What is the capital of india",stream=True)