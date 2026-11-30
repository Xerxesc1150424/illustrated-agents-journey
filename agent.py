from ollama import Client


class TinyAgent:
    """A minimal, modular, and educational agent framework"""

    def __init__(self, model: str = "gemma4:cloud", host: str = "http://localhost:11434"):
        # Chapter 2 & 3: the LLM. The local Ollama server runs local models
        # and forwards ":cloud" models to Ollama's cloud using your sign-in.
        self.llm = Client(host=host)
        self.model = model
        self.memory = None # Chapter 4: Add Memory
        self.tools = None # Chapter 5: Add tools
        self.planner = None # Chapter 6: Add Planning

    def run(self, task: str) -> str:
        """Run the agent on a task."""
        return self._step(task)

    def _step(self, task: str) -> str:
        """Perform a single step: send the task to the LLM and return its reply."""
        response = self.llm.chat(
            model=self.model,
            messages=[{"role": "user", "content": task}],
        )
        return response.message.content

    def _execute_action(self, action: str) -> str:
        """Execute a tool action."""
        # Placeholder - will be implemented in later chapters
        return f"Executed action: {action}."


if __name__ == "__main__":
    agent = TinyAgent()
    print(agent.run("In one sentence, what is an AI agent?"))
