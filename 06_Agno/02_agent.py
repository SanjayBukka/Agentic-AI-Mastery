from agno.agent import Agent
from agno.models.ollama import Ollama
from agno.memory.manager import MemoryManager
from agno.memory.strategies.summarize import SummarizeStrategy
from agno.learn.stores.user_memory import UserMemory
from rich.pretty import pprint

# User ID
user_id = "user_001"

# Create user memory store
user_memory = UserMemory()

# Create memory manager with summarization strategy
memory_manager = MemoryManager(
    user_memory=user_memory,
    strategy=SummarizeStrategy(max_tokens=800)
)

# Create Agno agent with Ollama (LLaMA)
agent = Agent(
    model=Ollama(
        id="llama3.2",
        host="http://localhost:11434"
    ),
    description="You are an AI with memory",
    memory_manager=memory_manager,
    markdown=True
)

# Run agent (streaming supported)
response = agent.run(
    "I love South Indian food. What's your favorite cuisine?",
    user_id=user_id
)

print(response)
