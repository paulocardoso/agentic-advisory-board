import yaml
from pathlib import Path
from typing import Dict, List
from ..logging import info, section
from ..memory.vectorstore import VectorMemory
from ..memory.transcript_store import TranscriptStore
from ..agents.operator import OperatorAgent
from ..agents.strategist import StrategistAgent
from ..agents.peerspar import PeerSparAgent
from ..agents.outsider import OutsiderAgent
from ..agents.reverse_mentor import ReverseMentorAgent
from .meeting import MeetingOutcome
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate


SYNTHESIS_TEMPLATE = """
    You are the **Board Synthesizer**. Merge the following role responses into one coherent advice.
    Provide: 1) Key Points of Alignment, 2) Contradictions & How to Resolve, 3) 5 Action Items (2 weeks), 4) Risks & Owner.


    Context:
    {context}
    Question: {question}


    Role Responses:
    {role_responses}
    """


class AdvisoryBoard:
    def __init__(self, roles_config: str = "board_roles.yml", vector_dir: str = ".vectorstore"):
        self.cfg = yaml.safe_load(Path(roles_config).read_text())
        self.sequence: List[str] = self.cfg.get("sequence", [])
        self.roles_cfg = self.cfg.get("roles", {})
        self.vector = VectorMemory(vector_dir)
        self.transcripts = TranscriptStore(vector_dir)
        self.synth_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)
        self.synth_prompt = PromptTemplate.from_template(SYNTHESIS_TEMPLATE)
        self._agents = {
            "Operator": OperatorAgent(),
            "Strategist": StrategistAgent(),
            "PeerSpar": PeerSparAgent(),
            "Outsider": OutsiderAgent(),
            "ReverseMentor": ReverseMentorAgent(),
        }


    def active_roles(self) -> List[str]:
        return [r for r in self.sequence if self.roles_cfg.get(r, {}).get("enabled", True)]


    def run_meeting(self, context: str, question: str, meeting_id: str = "session") -> MeetingOutcome:
        section("Starting AI Advisory Board Meeting")
        info(f"Roles: {', '.join(self.active_roles())}")
        info(f"Topic: {question}")
        responses: Dict[str, str] = {}


        # Retrieve a few memories
        prior = self.vector.search(question, k=3)
        memory_snippets = "\n\n".join(d.page_content for d in prior)
        merged_context = context + "\n\nPast memory snippets:\n" + memory_snippets


        for role in self.active_roles():
            agent = self._agents[role]
            out = agent.run(merged_context, question)
            responses[role] = out


        # Synthesis
        roles_text = "\n\n".join([f"## {k}\n{v}" for k, v in responses.items()])
        synthesis = self.synth_llm.invoke(
            self.synth_prompt.format(context=context, question=question, role_responses=roles_text)
        ).content


        # Persist transcript & memory
        transcript = f"# Meeting: {meeting_id}\n\nQuestion: {question}\n\n{roles_text}\n\n## Synthesis\n{synthesis}\n"
        p = self.transcripts.write(meeting_id, transcript)
        self.vector.add([]) # no-op but keeps index saved; you can add doc of synthesis if desired


        info(f"Transcript saved to {p}")
        return MeetingOutcome(responses=responses, synthesis=synthesis)