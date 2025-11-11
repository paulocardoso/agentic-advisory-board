from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from pathlib import Path


class BaseAgent:
    def __init__(self, name: str, prompt_file: str, temperature: float = 0.3, model: str = "gpt-4o-mini"):
        self.name = name
        self.template = Path(prompt_file).read_text()
        self.prompt = PromptTemplate.from_template(self.template)
        self.llm = ChatOpenAI(model=model, temperature=temperature)


    def run(self, context: str, question: str) -> str:
        msg = self.llm.invoke(self.prompt.format(context=context, question=question))
        return msg.content