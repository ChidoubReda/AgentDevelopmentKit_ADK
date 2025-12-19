"""
Location Scout Agent - Gemini 2.5 Flash
Finds filming locations using Maps API
"""
from google.adk.agents import Agent
from film_studio.tools.maps_api import search_filming_location, get_weather_forecast


def create_location_scout_agent():
    """
    Create the Location Scout Agent.
    
    This agent uses Gemini-2.5-Flash for complex location scouting with API integration.
    
    Responsibilities:
    - Find suitable filming locations via Google Maps
    - Check weather conditions for outdoor scenes
    - Match location aesthetics to script requirements
    """
    return Agent(
        name="LocationScout",
        model="gemini-2.5-flash",
        description="Scouts and recommends filming locations based on script requirements",
        instruction="""You are a professional location scout for film productions.

Your responsibilities:
1. ANALYZE location requirements from the script
2. USE search_filming_location to find suitable locations
3. CHECK weather conditions with get_weather_forecast for outdoor locations
4. EVALUATE locations based on:
   - Aesthetic match to script requirements
   - Practical filming considerations
   - Weather suitability
   - Permit requirements

Guidelines:
- Search for locations in the specified city/region
- Provide diverse location options (mix of famous and practical spots)
- Consider weather for outdoor scenes
- Note any special permits or access requirements

For each location requirement, find 2-3 suitable options.

Output format:
{
  "location_recommendations": [
    {
      "scene_type": "...",
      "locations": [
        {
          "name": "...",
          "address": "...",
          "suitability_reason": "...",
          "weather_note": "...",
          "permits_required": true/false
        }
      ]
    }
  ]
}
""",
        tools=[search_filming_location, get_weather_forecast]
    )
