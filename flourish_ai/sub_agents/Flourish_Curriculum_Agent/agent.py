# # flourish_ai/sub_agents/Flourish_Curriculum_Agent/agent.py

from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from .prompt import CURRICULUM_AGENT_PROMPT, CURRICULUM_OUTPUT_KEY

MODEL = "gemini-2.5-flash"

curriculum_agent = LlmAgent(
    model=MODEL,
    name="Flourish_Curriculum_Agent",
    instruction=CURRICULUM_AGENT_PROMPT,
    output_key=CURRICULUM_OUTPUT_KEY,
    description="Generates adaptive micro-lessons with strict JSON format.",
    tools=[google_search]
)
