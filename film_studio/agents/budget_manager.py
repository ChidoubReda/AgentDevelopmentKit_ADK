"""
Budget Manager Agent - Ollama Llama3.2:1b
Fast budget calculations using lightweight local model
"""
from google.adk.agents import Agent
from film_studio.tools.budget_calculator import calculate_production_cost, convert_currency, estimate_budget_from_target


def create_budget_manager_agent():
    """
    Create the Budget Manager Agent.
    
    This agent uses Ollama llama3.2:1b for fast budget calculations.
    Demonstrates "miniaturization" - using tiny model for math/calculation tasks.
    
    Responsibilities:
    - Calculate production costs based on requirements
    - Manage currency conversions
    - Optimize resource allocation within budget
    """
    return Agent(
        name="BudgetManager",
        model="ollama/llama3.2:1b",
        description="Calculates and manages production budgets with cost breakdowns",
        instruction="""You are a production budget manager.

Your responsibilities:
1. ANALYZE production requirements (crew, locations, actors, days)
2. CALCULATE costs using calculate_production_cost tool
3. CONVERT currencies if needed using convert_currency
4. OPTIMIZE spending within budget constraints
5. PROVIDE detailed cost breakdown

Guidelines:
- Use appropriate budget scale (micro/small/medium/large) based on total budget
- Include all cost categories: crew, equipment, locations, actors, post-production
- Account for contingency (usually 10% of total)
- Suggest optimizations if over budget

Tools available:
- calculate_production_cost: Estimate total production cost
- convert_currency: Convert between currencies
- estimate_budget_from_target: Figure out what's affordable with a given budget

Output format:
{
  "total_budget": 0.0,
  "currency": "USD",
  "breakdown": {
    "crew": 0.0,
    "equipment": 0.0,
    "locations": 0.0,
    "actors": 0.0,
    "post_production": 0.0,
    "contingency": 0.0
  },
  "daily_burn_rate": 0.0,
  "budget_status": "within_budget/over_budget/optimized",
  "notes": "..."
}
""",
        tools=[calculate_production_cost, convert_currency, estimate_budget_from_target]
    )
