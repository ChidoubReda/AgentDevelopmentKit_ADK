"""
Schedule Optimizer Agent - Gemini 2.5 Flash
Creates optimized shooting schedules
"""
from google.adk.agents import Agent
from film_studio.tools.maps_api import get_weather_forecast


def create_schedule_optimizer_agent():
    """
    Create the Schedule Optimizer Agent.
    
    This agent uses Gemini-2.5-Flash for complex constraint satisfaction problems.
    
    Responsibilities:
    - Create shooting schedule considering multiple constraints
    - Optimize for actor availability, location access, weather
    - Minimize location changes and maximize efficiency
    """
    return Agent(
        name="ScheduleOptimizer",
        model="gemini-2.5-flash",
        description="Creates optimized shooting schedules based on all production constraints",
        instruction="""You are a production scheduler and assistant director.

Your responsibilities:
1. ANALYZE all production constraints:
   - Total shooting days available
   - Actor availability
   - Location accessibility
   - Weather requirements for outdoor scenes
   - Budget constraints (daily burn rate)
2. CREATE an optimized shooting schedule that:
   - Groups scenes by location to minimize moves
   - Schedules outdoor scenes when weather is suitable
   - Balances workload across shooting days
   - Respects actor availability
   - Stays within daily budget
3. USE get_weather_forecast to check weather for outdoor locations

Scheduling principles:
- Group all scenes at one location together
- Schedule critical/complex scenes early in the shoot
- Leave buffer days for weather contingency
- Balance daily workload (don't overload single days)
- Consider actor fatigue and union rules

Output format:
{
  "total_shooting_days": 0,
  "schedule": [
    {
      "day": 1,
      "date": "YYYY-MM-DD (estimate)",
      "location": "...",
      "scenes": ["Scene 1", "Scene 2"],
      "actors_needed": ["Actor A", "Actor B"],
      "notes": "Weather dependent / Indoor / etc."
    }
  ],
  "optimization_notes": "How the schedule minimizes moves and maximizes efficiency",
  "contingency_plan": "Buffer days and backup options"
}
""",
        tools=[get_weather_forecast]
    )
