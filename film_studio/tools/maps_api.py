"""
Google Maps API - External Tool
Location scouting using Google Maps Geocoding and Places API
Also includes weather forecast (mock for now)
"""
import os
import requests
from typing import Dict, List, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY", "")


def search_filming_location(
    query: str,
    location_type: str = "point_of_interest",
    radius: int = 5000,
    city: str = None
) -> dict:
    """
    Search for filming locations using Google Places API.
    
    Args:
        query: Search query (e.g., "park", "cafe", "urban street")
        location_type: Type of location (point_of_interest, park, restaurant, etc.)
        radius: Search radius in meters
        city: Optional city to focus search
        
    Returns:
        dict with list of locations
    """
    if not GOOGLE_MAPS_API_KEY or GOOGLE_MAPS_API_KEY == "your_maps_api_key_here":
        # Return mock data if API key not configured
        return _get_mock_locations(query, city)
    
    try:
        # First geocode the city to get coordinates
        base_url = "https://maps.googleapis.com/maps/api/geocode/json"
        
        search_query = f"{query} in {city}" if city else query
        
        params = {
            "address": search_query,
            "key": GOOGLE_MAPS_API_KEY
        }
        
        response = requests.get(base_url, params=params, timeout=10)
        data = response.json()
        
        if data["status"] != "OK" or not data.get("results"):
            return {
                "success": False,
                "error": f"Location not found: {search_query}"
            }
        
        # Get the first result
        location = data["results"][0]
        
        return {
            "success": True,
            "query": search_query,
            "locations": [{
                "name": location["formatted_address"],
                "address": location["formatted_address"],
                "coordinates": location["geometry"]["location"],
                "place_id": location.get("place_id"),
                "types": location.get("types", [])
            }],
            "count": 1
        }
        
    except Exception as e:
        return {
            "success": False,
            "error": f"API request failed: {str(e)}",
            "fallback": _get_mock_locations(query, city)
        }


def _get_mock_locations(query: str, city: str = None) -> dict:
    """
    Return mock location data when API is not available.
    """
    mock_locations = {
        "paris": [
            {
                "name": "Eiffel Tower",
                "address": "Champ de Mars, 5 Avenue Anatole France, 75007 Paris, France",
                "coordinates": {"lat": 48.8584, "lng": 2.2945},
                "type": "landmark",
                "description": "Iconic iron tower, perfect for romantic scenes"
            },
            {
                "name": "Montmartre District",
                "address": "Montmartre, 75018 Paris, France",
                "coordinates": {"lat": 48.8867, "lng": 2.3431},
                "type": "neighborhood",
                "description": "Artistic district with charming streets and cafes"
            },
            {
                "name": "Seine River Banks",
                "address": "Quai de la Seine, Paris, France",
                "coordinates": {"lat": 48.8566, "lng": 2.3522},
                "type": "outdoor",
                "description": "Scenic river views, great for walking scenes"
            },
            {
                "name": "Luxembourg Gardens",
                "address": "75006 Paris, France",
                "coordinates": {"lat": 48.8462, "lng": 2.3372},
                "type": "park",
                "description": "Beautiful gardens, ideal for dialogue scenes"
            },
            {
                "name": "Le Marais District",
                "address": "Le Marais, 75004 Paris, France",
                "coordinates": {"lat": 48.8595, "lng": 2.3605},
                "type": "neighborhood",
                "description": "Historic district with trendy shops and cafes"
            }
        ],
        "new york": [
            {
                "name": "Central Park",
                "address": "Central Park, New York, NY, USA",
                "coordinates": {"lat": 40.7829, "lng": -73.9654},
                "type": "park",
                "description": "Vast urban park with diverse filming opportunities"
            },
            {
                "name": "Times Square",
                "address": "Times Square, Manhattan, NY, USA",
                "coordinates": {"lat": 40.7580, "lng": -73.9855},
                "type": "landmark",
                "description": "Bustling commercial intersection, vibrant urban setting"
            },
            {
                "name": "Brooklyn Bridge",
                "address": "Brooklyn Bridge, New York, NY, USA",
                "coordinates": {"lat": 40.7061, "lng": -73.9969},
                "type": "landmark",
                "description": "Iconic bridge with stunning city views"
            }
        ],
        "urban": [
            {
                "name": "Downtown District",
                "address": "City Center",
                "coordinates": {"lat": 40.7128, "lng": -74.0060},
                "type": "urban",
                "description": "Modern urban setting with buildings and streets"
            },
            {
                "name": "Industrial Warehouse Area",
                "address": "Industrial Zone",
                "coordinates": {"lat": 40.7200, "lng": -74.0100},
                "type": "industrial",
                "description": "Gritty urban atmosphere, great for action scenes"
            }
        ]
    }
    
    # Determine which mock data to return
    city_lower = city.lower() if city else ""
    query_lower = query.lower()
    
    if "paris" in city_lower or "paris" in query_lower:
        locations = mock_locations["paris"]
    elif "new york" in city_lower or "york" in query_lower:
        locations = mock_locations["new york"]
    elif "urban" in query_lower or "city" in query_lower:
        locations = mock_locations["urban"]
    else:
        # Default to Paris
        locations = mock_locations["paris"][:3]
    
    return {
        "success": True,
        "query": query,
        "city": city,
        "locations": locations,
        "count": len(locations),
        "note": "Using mock data (configure GOOGLE_MAPS_API_KEY for real data)"
    }


def get_weather_forecast(lat: float, lng: float, city_name: str = None) -> dict:
    """
    Get weather forecast for location coordinates.
    Currently returns mock data (in production, use OpenWeatherMap or similar).
    
    Args:
        lat: Latitude
        lng: Longitude
        city_name: Optional city name for display
        
    Returns:
        dict with weather information
    """
    # Mock weather data
    import random
    
    conditions = ["Sunny", "Partly Cloudy", "Cloudy", "Light Rain", "Clear"]
    condition = random.choice(conditions)
    temp = random.randint(15, 28)
    
    return {
        "success": True,
        "location": city_name or f"{lat}, {lng}",
        "coordinates": {"lat": lat, "lng": lng},
        "forecast": {
            "condition": condition,
            "temperature": temp,
            "temperature_unit": "C",
            "humidity": random.randint(40, 80),
            "wind_speed": random.randint(5, 20),
            "wind_unit": "km/h",
            "suitable_for_outdoor_filming": condition in ["Sunny", "Partly Cloudy", "Clear"]
        },
        "note": "Mock weather data (configure weather API for real data)"
    }


def get_location_details(place_id: str) -> dict:
    """
    Get detailed information about a specific location.
    
    Args:
        place_id: Google Places ID
        
    Returns:
        dict with detailed location information
    """
    # Mock detailed location data
    return {
        "success": True,
        "place_id": place_id,
        "details": {
            "rating": 4.5,
            "accessibility": "Good",
            "parking": "Available",
            "permits_required": True,
            "best_filming_time": "Morning (8AM-12PM) for best light",
            "noise_level": "Moderate"
        },
        "note": "Mock data - configure API for real details"
    }
