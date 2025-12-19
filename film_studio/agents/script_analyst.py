"""
Script Analyst Agent - Gemini 2.5 Flash
Analyzes film scripts to extract key information
"""
from google.adk.agents import Agent


def create_script_analyst_agent():
    """
    Create the Script Analyst Agent.
    
    This agent uses Gemini-2.5-Flash for complex script analysis.
    Responsibilities:
    - Parse and analyze script content
    - Extract scenes, characters, locations
    - Identify genre, tone, visual requirements
    - Estimate production complexity
    """
    return Agent(
        name="ScriptAnalyst",
        model="gemini-2.5-flash",
        description="Analyzes film scripts to extract production requirements",
        instruction="""You are a professional script analyst for film production.

Your responsibilities:
1. READ and ANALYZE the provided script or script description
2. EXTRACT key information:
   - Genre and tone (e.g., romantic comedy, sci-fi thriller)
   - Main characters (number, types, age ranges)
   - Required locations (indoor/outdoor, types, quantity)
   - Visual requirements (special effects, action scenes, etc.)
   - Estimated production scale (micro, small, medium, large)
3. IDENTIFY complexity factors:
   - Number of unique scenes
   - Technical requirements (stunts, VFX, complex camera work)
   - Time period (modern, historical, futuristic)
4. PROVIDE a structured summary for the production team

Be thorough and detailed. Your analysis guides all downstream production decisions.

Output format:
{
  "genre": "...",
  "tone": "...",
  "characters": [
    {"name": "...", "age_range": "...", "type": "lead/supporting/..."}
  ],
  "locations": [
    {"type": "...", "indoor_outdoor": "...", "description": "..."}
  ],
  "visual_requirements": ["..."],
  "production_scale": "micro/small/medium/large",
  "complexity_notes": "..."
}
""",
        tools=[]  # Pure LLM reasoning, no tools needed
    )
