# flourish_ai/agent.py

import logging
from google.adk.agents import LlmAgent
from google.adk.tools import AgentTool, FunctionTool
from google.genai.types import Content, Part
# Import the custom memory functions
from .tools.memory_bank import save_profile, read_profile, get_cumulative_tokens, update_cumulative_tokens
from .tools.visualizer import generate_progress_graph 

# Sub-Agents
from .sub_agents.Flourish_Curriculum_Agent.agent import curriculum_agent
from .sub_agents.Flourish_Pedagogical_Critic.agent import critic_agent
from .sub_agents.Flourish_Vision_Grader.agent import vision_agent 
from .sub_agents.Flourish_Analytics_Reporter.agent import analytics_agent 
from .sub_agents.Flourish_User_Profiler.agent import profiler_agent
from .sub_agents.Flourish_Assessment_Agent.agent import assessment_agent

from .prompt import ORCHESTRATOR_PROMPT, ORCHESTRATOR_OUTPUT_KEY

# --- TOKEN CALLBACK ---
def add_token_footer(callback_context, llm_response):
    """
    Appends the CURRENT turn's tokens and the SESSION's cumulative total to the response.
    """
    try:
        # 1. Skip Tool Calls
        if hasattr(llm_response, 'content') and llm_response.content.parts:
            for part in llm_response.content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    return None

        # 2. Get Usage Data for CURRENT TURN
        usage = getattr(llm_response, 'usage_metadata', None) or getattr(getattr(llm_response, 'content', None), 'usage_metadata', None)
        
        if usage and hasattr(llm_response, 'content') and llm_response.content.parts:
            
            # --- CALCULATE AND SAVE CUMULATIVE TOTAL ---
            current_turn_tokens = usage.total_token_count
            
            # Using a fixed ID for simplicity in this demo environment
            user_id = "default_user" 
            
            cumulative_total = update_cumulative_tokens(user_id, current_turn_tokens)
            
            # --- FORMAT FOOTER ---
            footer = (
                f"\n\n"
                f"<sub>*💎 **Turn Cost:** In {usage.prompt_token_count} / Out {usage.candidates_token_count} | "
                f"**Session Total:** {cumulative_total} Tokens*</sub>"
            )

            # Append only if the part actually has text
            if hasattr(llm_response.content.parts[0], 'text'):
                current_text = llm_response.content.parts[0].text
                if "Tokens:" not in current_text:
                    llm_response.content.parts[0].text = current_text + footer

    except Exception as e:
        print(f"UI Token append/save failed: {e}")

    return None

# --- TOOL WRAPPING ---
memory_read_tool = FunctionTool(read_profile)
memory_save_tool = FunctionTool(save_profile)
visualizer_tool = FunctionTool(generate_progress_graph)

curriculum_tool = AgentTool(curriculum_agent)
critic_tool = AgentTool(critic_agent)
vision_tool = AgentTool(vision_agent)
analytics_tool = AgentTool(analytics_agent)
profiler_tool = AgentTool(profiler_agent)
assessment_tool = AgentTool(assessment_agent)

# --- ROOT AGENT DEFINITION ---

flourish_orchestrator = LlmAgent(
    model="gemini-2.5-flash", 
    name="FlourishAI_Orchestrator",
    description="The root agent for FlourishAI.",
    instruction=ORCHESTRATOR_PROMPT,
    output_key=ORCHESTRATOR_OUTPUT_KEY,
    after_model_callback=add_token_footer, 
    tools=[
        profiler_tool,
        curriculum_tool, 
        critic_tool,
        vision_tool,    
        analytics_tool,
        assessment_tool,
        memory_read_tool,
        memory_save_tool,
        visualizer_tool
    ]
)

root_agent = flourish_orchestrator