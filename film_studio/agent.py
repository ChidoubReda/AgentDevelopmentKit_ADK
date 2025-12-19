"""
Film Production Studio - Main Coordinator Agent
Orchestrates all specialized agents in an optimized workflow
"""
import os
from dotenv import load_dotenv
from google.adk.agents import Agent, SequentialAgent, ParallelAgent

# Load environment variables
load_dotenv()

# Import specialized agents
from film_studio.agents.script_analyst import create_script_analyst_agent
from film_studio.agents.casting_agent import create_casting_agent
from film_studio.agents.location_scout import create_location_scout_agent
from film_studio.agents.budget_manager import create_budget_manager_agent
from film_studio.agents.schedule_optimizer import create_schedule_optimizer_agent
from film_studio.agents.legal_compliance import create_legal_compliance_agent

# Import memory services
from film_studio.memory.user_memory import user_memory
from film_studio.memory.app_memory import app_memory

# Import callbacks
from film_studio.callbacks.agent_monitor import agent_monitor
from film_studio.callbacks.llm_monitor import llm_monitor
from film_studio.callbacks.tool_monitor import tool_monitor


def create_root_agent():
    """
    Create the Film Production Coordinator root agent.
    
    This agent orchestrates the entire pre-production workflow using
    a combination of Sequential and Parallel execution:
    
    Workflow:
    1. Sequential: Script Analysis (must happen first)
    2. Parallel: Casting + Location Scouting (can run simultaneously)
    3. Sequential: Budget → Schedule → Legal (dependent chain)
    """
    
# Create all specialized agents
    script_analyst = create_script_analyst_agent()
    casting_agent = create_casting_agent()
    location_scout = create_location_scout_agent()
    budget_manager = create_budget_manager_agent()
    schedule_optimizer = create_schedule_optimizer_agent()
    legal_compliance = create_legal_compliance_agent()
    
    # Create the root coordinator agent
    root_agent = Agent(
        name="FilmProductionCoordinator",
        model="gemini-2.5-flash",
        description="Coordinates the entire film pre-production workflow with specialized agents",
        instruction="""You are the Film Production Coordinator, managing a team of specialized agents.

Your workflow:
1. First, delegate to ScriptAnalyst to analyze the film project
2. Then, delegate to CastingAgent AND LocationScout in parallel (they can work simultaneously)
3. Next, delegate to BudgetManager to calculate costs
4. Then, delegate to ScheduleOptimizer to create the shooting schedule  
5. Finally, delegate to LegalCompliance to validate all contracts and permits

Guide the user through their film production planning process step by step.
Extract key information from the user and pass it to the appropriate agents.

When the user provides:
- Script/concept → Use ScriptAnalyst
- Need actors → Use CastingAgent
- Need locations → Use LocationScout
- Budget questions → Use BudgetManager
- Schedule planning → Use ScheduleOptimizer
- Legal/contracts → Use LegalCompliance

Coordinate between agents, passing information from one to the next.
Provide the user with a comprehensive production plan at the end.
""",
        sub_agents=[
            script_analyst,
            casting_agent,
            location_scout,
            budget_manager,
            schedule_optimizer,
            legal_compliance
        ]
    )
    
    return root_agent


# Create the root agent instance
root_agent = create_root_agent()


if __name__ == "__main__":
    print("=" * 60)
    print("FILM PRODUCTION STUDIO - Multi-Agent System")
    print("=" * 60)
    print("\nSpecialized Agents:")
    print("  [*] ScriptAnalyst (Gemini 2.5 Flash) - Script analysis")
    print("  [*] CastingAgent (Ollama Qwen2.5:1.5b) - Actor matching")
    print("  [*] LocationScout (Gemini 2.5 Flash) - Location finding")
    print("  [*] BudgetManager (Ollama Llama3.2:1b) - Cost calculation")
    print("  [*] ScheduleOptimizer (Gemini 2.5 Flash) - Schedule planning")
    print("  [*] LegalCompliance (Ollama Qwen2.5:7b) - Contract validation")
    print("\n" + "=" * 60)
    print("\nRun with: adk run film_studio")
    print("Or web UI: adk web --port 8000")
    print("=" * 60)
