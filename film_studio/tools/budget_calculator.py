"""
Budget Calculator - Custom Tool
Handles production cost estimation and currency conversion
"""
import os
from typing import Dict, Optional


# Mock exchange rates (in production, use real API like exchangerate-api.com)
EXCHANGE_RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "GBP": 0.79,
    "CAD": 1.36,
    "AUD": 1.52
}


# Cost templates by production scale
COST_TEMPLATES = {
    "micro": {  # Under $50K
        "crew_daily_rate": 500,
        "equipment_daily_rate": 300,
        "location_daily_rate": 200,
        "actor_daily_rate": 800,
        "post_production_percent": 0.15
    },
    "small": {  # $50K - $500K
        "crew_daily_rate": 1500,
        "equipment_daily_rate": 1000,
        "location_daily_rate": 800,
        "actor_daily_rate": 2500,
        "post_production_percent": 0.20
    },
    "medium": {  # $500K - $2M
        "crew_daily_rate": 3000,
        "equipment_daily_rate": 2500,
        "location_daily_rate": 2000,
        "actor_daily_rate": 5000,
        "post_production_percent": 0.25
    },
    "large": {  # Over $2M
        "crew_daily_rate": 5000,
        "equipment_daily_rate": 5000,
        "location_daily_rate": 5000,
        "actor_daily_rate": 10000,
        "post_production_percent": 0.30
    }
}


def convert_currency(amount: float, from_currency: str = "USD", to_currency: str = "USD") -> dict:
    """
    Convert currency between different currencies.
    
    Args:
        amount: Amount to convert
        from_currency: Source currency code (USD, EUR, GBP, etc.)
        to_currency: Target currency code
        
    Returns:
        dict with converted amount and exchange rate
    """
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()
    
    if from_currency not in EXCHANGE_RATES or to_currency not in EXCHANGE_RATES:
        return {
            "success": False,
            "error": f"Currency not supported. Available: {', '.join(EXCHANGE_RATES.keys())}"
        }
    
    # Convert to USD first, then to target currency
    amount_in_usd = amount / EXCHANGE_RATES[from_currency]
    converted_amount = amount_in_usd * EXCHANGE_RATES[to_currency]
    
    return {
        "success": True,
        "original_amount": amount,
        "original_currency": from_currency,
        "converted_amount": round(converted_amount, 2),
        "converted_currency": to_currency,
        "exchange_rate": round(EXCHANGE_RATES[to_currency] / EXCHANGE_RATES[from_currency], 4)
    }


def calculate_production_cost(
    shooting_days: int,
    num_actors: int,
    num_locations: int,
    budget_scale: str = "small",
    currency: str = "USD"
) -> dict:
    """
    Calculate estimated production costs based on project parameters.
    
    Args:
        shooting_days: Number of shooting days
        num_actors: Number of actors
        num_locations: Number of filming locations
        budget_scale: Scale of production (micro, small, medium, large)
        currency: Currency for the budget
        
    Returns:
        dict with detailed cost breakdown
    """
    if budget_scale not in COST_TEMPLATES:
        return {
            "success": False,
            "error": f"Invalid budget scale. Choose from: {', '.join(COST_TEMPLATES.keys())}"
        }
    
    template = COST_TEMPLATES[budget_scale]
    
    # Calculate base costs
    crew_cost = template["crew_daily_rate"] * shooting_days
    equipment_cost = template["equipment_daily_rate"] * shooting_days
    location_cost = template["location_daily_rate"] * num_locations * shooting_days
    actor_cost = template["actor_daily_rate"] * num_actors * shooting_days
    
    # Subtotal
    production_subtotal = crew_cost + equipment_cost + location_cost + actor_cost
    
    # Post-production costs
    post_production_cost = production_subtotal * template["post_production_percent"]
    
    # Contingency (10% of total)
    subtotal_with_post = production_subtotal + post_production_cost
    contingency = subtotal_with_post * 0.10
    
    # Total
    total_cost = subtotal_with_post + contingency
    
    # Convert to requested currency if not USD
    if currency != "USD":
        conversion = convert_currency(total_cost, "USD", currency)
        total_cost = conversion["converted_amount"]
        production_subtotal = convert_currency(production_subtotal, "USD", currency)["converted_amount"]
        post_production_cost = convert_currency(post_production_cost, "USD", currency)["converted_amount"]
        contingency = convert_currency(contingency, "USD", currency)["converted_amount"]
    
    return {
        "success": True,
        "budget_scale": budget_scale,
        "currency": currency,
        "shooting_days": shooting_days,
        "num_actors": num_actors,
        "num_locations": num_locations,
        "breakdown": {
            "crew": round(crew_cost, 2),
            "equipment": round(equipment_cost, 2),
            "locations": round(location_cost, 2),
            "actors": round(actor_cost, 2),
            "production_subtotal": round(production_subtotal, 2),
            "post_production": round(post_production_cost, 2),
            "contingency": round(contingency, 2)
        },
        "total_cost": round(total_cost, 2),
        "daily_burn_rate": round(total_cost / shooting_days, 2)
    }


def estimate_budget_from_target(
    target_budget: float,
    shooting_days: int,
    currency: str = "USD"
) -> dict:
    """
    Reverse calculate what can be afforded with a given budget.
    
    Args:
        target_budget: Total available budget
        shooting_days: Number of shooting days
        currency: Budget currency
        
    Returns:
        dict with recommendations for actors, locations, and scale
    """
    # Determine scale based on total budget
    if target_budget < 50000:
        scale = "micro"
    elif target_budget < 500000:
        scale = "small"
    elif target_budget < 2000000:
        scale = "medium"
    else:
        scale = "large"
    
    template = COST_TEMPLATES[scale]
    
    # Account for post-production and contingency (approximately 35% of total)
    available_for_production = target_budget * 0.65
    
    # Estimate what can be afforded
    daily_budget = available_for_production / shooting_days
    
    # Rough allocation: 30% crew, 25% equipment, 20% locations, 25% actors
    affordable_crew_days = daily_budget * 0.30 / template["crew_daily_rate"]
    affordable_equipment_days = daily_budget * 0.25 / template["equipment_daily_rate"]
    affordable_actors = (daily_budget * 0.25 / template["actor_daily_rate"])
    affordable_locations = (daily_budget * 0.20 / (template["location_daily_rate"] * shooting_days))
    
    return {
        "success": True,
        "target_budget": target_budget,
        "currency": currency,
        "recommended_scale": scale,
        "shooting_days": shooting_days,
        "recommendations": {
            "max_actors": max(1, int(affordable_actors)),
            "max_locations": max(1, int(affordable_locations)),
            "daily_budget": round(daily_budget, 2),
            "production_budget": round(available_for_production, 2),
            "post_and_contingency": round(target_budget - available_for_production, 2)
        },
        "note": "These are rough estimates. Actual costs may vary based on specific requirements."
    }
