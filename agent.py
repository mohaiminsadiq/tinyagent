from llm import LLM
from trajectory import Trajectory
from memory import Memory

class TinyAgent:
    """A minimal, modular, and educational agent framework."""

    def __init__(self, llm: LLM, memory: Memory):
        self.llm = llm 
        self.memory = memory 
        self.tools = None
        self.planner = None

        self.trajectory = Trajectory()

    def run(self, task: str) -> str:
        """Run the agent on a task."""
        self.memory.add(role="user", content=task)
        self.trajectory.new_run(task)
        return self._step(task)

    def _step(self, task: str) -> str:
        """Perform a single step."""
        messages = [{"role": "user", "content": task}]
        response = self.llm.generate(self.memory.get_messages())
        self.memory.add(role="assistant", content=response.content)
        self.trajectory.add_step(response)
        return response.content

    def _execute_action(self, action: str) -> str:
        """Execute a tool action."""
        return f"Executed action: {action}"