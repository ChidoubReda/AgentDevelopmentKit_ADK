"""
App Memory - Global application data
Manages catalogs and templates accessible to all agents
"""
import json
import os
from typing import Dict, List, Optional
from pathlib import Path


class AppMemory:
    """Manages global application memory (catalogs, templates)"""
    
    def __init__(self, data_dir: str = None):
        """
        Initialize App Memory with data directory.
        
        Args:
            data_dir: Path to data directory (defaults to ./data)
        """
        if data_dir is None:
            data_dir = os.path.join(os.path.dirname(__file__), "..", "data")
        
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        
        self.actors_file = self.data_dir / "actors_catalog.json"
        self.locations_file = self.data_dir / "locations_catalog.json"
        self.budget_templates_file = self.data_dir / "budget_templates.json"
        
        # Initialize data files if they don't exist
        self._initialize_catalogs()
    
    def _initialize_catalogs(self):
        """Create default catalog files if they don't exist"""
        if not self.actors_file.exists():
            default_actors = self._get_default_actors()
            self._save_json(self.actors_file, default_actors)
        
        if not self.locations_file.exists():
            default_locations = self._get_default_locations()
            self._save_json(self.locations_file, default_locations)
        
        if not self.budget_templates_file.exists():
            default_templates = self._get_default_budget_templates()
            self._save_json(self.budget_templates_file, default_templates)
    
    def get_actors_catalog(self) -> List[Dict]:
        """Get the full actors catalog"""
        return self._load_json(self.actors_file)
    
    def search_actors(
        self,
        age_range: tuple = None,
        actor_type: str = None,
        max_rate: float = None
    ) -> List[Dict]:
        """
        Search actors by criteria.
        
        Args:
            age_range: Tuple of (min_age, max_age)
            actor_type: Type of actor (lead, supporting, character, etc.)
            max_rate: Maximum daily rate in USD
            
        Returns:
            List of matching actors
        """
        actors = self.get_actors_catalog()
        results = actors
        
        if age_range:
            min_age, max_age = age_range
            results = [a for a in results if min_age <= a["age"] <= max_age]
        
        if actor_type:
            results = [a for a in results if a["type"].lower() == actor_type.lower()]
        
        if max_rate:
            results = [a for a in results if a["daily_rate"] <= max_rate]
        
        return results
    
    def get_locations_catalog(self) -> List[Dict]:
        """Get the full locations catalog"""
        return self._load_json(self.locations_file)
    
    def get_budget_templates(self) -> Dict:
        """Get budget templates"""
        return self._load_json(self.budget_templates_file)
    
    def _load_json(self, filepath: Path) -> any:
        """Load JSON file"""
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _save_json(self, filepath: Path, data: any):
        """Save JSON file"""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    @staticmethod
    def _get_default_actors() -> List[Dict]:
        """Get default actors catalog"""
        return [
            {
                "id": "A001",
                "name": "Emma Laurent",
                "age": 28,
                "type": "lead",
                "specialty": "romantic comedy",
                "daily_rate": 3000,
                "availability": "high"
            },
            {
                "id": "A002",
                "name": "Lucas Moreau",
                "age": 35,
                "type": "lead",
                "specialty": "action, thriller",
                "daily_rate": 4500,
                "availability": "medium"
            },
            {
                "id": "A003",
                "name": "Sophie Bernard",
                "age": 42,
                "type": "supporting",
                "specialty": "drama",
                "daily_rate": 2000,
                "availability": "high"
            },
            {
                "id": "A004",
                "name": "Marc Dubois",
                "age": 55,
                "type": "character",
                "specialty": "comedy, character roles",
                "daily_rate": 1800,
                "availability": "high"
            },
            {
                "id": "A005",
                "name": "Léa Rousseau",
                "age": 24,
                "type": "lead",
                "specialty": "sci-fi, fantasy",
                "daily_rate": 2500,
                "availability": "high"
            },
            {
                "id": "A006",
                "name": "Antoine Martin",
                "age": 31,
                "type": "supporting",
                "specialty": "thriller, drama",
                "daily_rate": 2200,
                "availability": "medium"
            },
            {
                "id": "A007",
                "name": "Claire Petit",
                "age": 39,
                "type": "lead",
                "specialty": "drama, romance",
                "daily_rate": 3500,
                "availability": "low"
            },
            {
                "id": "A008",
                "name": "Thomas Garcia",
                "age": 26,
                "type": "supporting",
                "specialty": "comedy, action",
                "daily_rate": 1500,
                "availability": "high"
            }
        ]
    
    @staticmethod
    def _get_default_locations() -> List[Dict]:
        """Get default locations catalog"""
        return [
            {
                "id": "L001",
                "name": "Historic Chateau",
                "type": "indoor",
                "capacity": 50,
                "daily_rate": 2000,
                "permits_required": True
            },
            {
                "id": "L002",
                "name": "Modern Studio Loft",
                "type": "indoor",
                "capacity": 30,
                "daily_rate": 800,
                "permits_required": False
            },
            {
                "id": "L003",
                "name": "Urban Street (Controlled)",
                "type": "outdoor",
                "capacity": 100,
                "daily_rate": 1500,
                "permits_required": True
            },
            {
                "id": "L004",
                "name": "Park/Garden",
                "type": "outdoor",
                "capacity": 200,
                "daily_rate": 500,
                "permits_required": True
            },
            {
                "id": "L005",
                "name": "Industrial Warehouse",
                "type": "indoor",
                "capacity": 150,
                "daily_rate": 1200,
                "permits_required": False
            }
        ]
    
    @staticmethod
    def _get_default_budget_templates() -> Dict:
        """Get default budget templates"""
        return {
            "genre_modifiers": {
                "romantic_comedy": 1.0,
                "drama": 1.1,
                "thriller": 1.2,
                "action": 1.5,
                "sci-fi": 1.8,
                "fantasy": 1.7,
                "documentary": 0.8
            },
            "equipment_packages": {
                "basic": 500,
                "standard": 1500,
                "premium": 3000,
                "cinema": 5000
            }
        }


# Global instance
app_memory = AppMemory()
