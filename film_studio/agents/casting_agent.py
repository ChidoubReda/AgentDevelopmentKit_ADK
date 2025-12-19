"""
Casting Agent - Ollama Qwen2.5:1.5b
Fast actor matching using lightweight local model
"""
from google.adk.agents import Agent
from film_studio.memory.app_memory import app_memory


def search_actors_tool(age_min: int = None, age_max: int = None, actor_type: str = None, specialty: str = None) -> dict:
    """
    Search for actors in the catalog.
    
    Args:
        age_min: Minimum age
        age_max: Maximum age
        actor_type: Type of actor (lead, supporting, character)
        specialty: Genre specialty
        
    Returns:
        dict with matching actors
    """
    actors = app_memory.get_actors_catalog()
    
    results = actors
    
    # Filter by age
    if age_min is not None or age_max is not None:
        age_min = age_min or 0
        age_max = age_max or 100
        results = [a for a in results if age_min <= a["age"] <= age_max]
    
    # Filter by type
    if actor_type:
        results = [a for a in results if a["type"].lower() == actor_type.lower()]
    
    # Filter by specialty
    if specialty:
        results = [a for a in results if specialty.lower() in a["specialty"].lower()]
    
    return {
        "success": True,
        "count": len(results),
        "actors": results[:10]  # Limit to top 10
    }


def create_casting_agent():
    """
    Create the Casting Agent.
    
    This agent uses Ollama qwen2.5:1.5b for fast, simple actor matching.
    Demonstrates "miniaturization" - using lightweight model for straightforward tasks.
    
    Responsibilities:
    - Match character profiles to actor database
    - Consider age, type, and availability
    - Suggest 2-3 actors per role
    """
    return Agent(
        name="CastingAgent",
        model="ollama/qwen2.5:1.5b-instruct",
        description="Matches actors to character roles based on production requirements",
        instruction="""You are a professional casting director.

Your responsibilities:
1. ANALYZE character requirements from the script analysis
2. SEARCH the actor catalog using the search_actors_tool
3. MATCH actors to roles based on:
   - Age appropriateness
   - Actor type (lead, supporting, character)
   - Specialty/genre fit
   - Availability
4. SUGGEST 2-3 options per main role

Guidelines:
- Prioritize actors with matching specialty for the genre
- Consider daily rates vs budget constraints
- Prefer "high" availability actors for lead roles
- Provide brief justification for each suggestion

Output format:
{
  "casting_suggestions": [
    {
      "role": "Character Name",
      "suggested_actors": [
        {"name": "...", "reason": "..."}
      ]
    }
  ]
}
""",
        tools=[search_actors_tool]
    )
