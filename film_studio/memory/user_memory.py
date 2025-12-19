"""
User Memory - Persistent user preferences and history
Stores director/producer preferences across sessions
"""
import json
import os
from typing import Dict, List, Optional
from pathlib import Path
from datetime import datetime


class UserMemory:
    """Manages user-specific memory (preferences, history)"""
    
    def __init__(self, storage_dir: str = None):
        """
        Initialize User Memory with storage directory.
        
        Args:
            storage_dir: Path to storage directory (defaults to ./data/users)
        """
        if storage_dir is None:
            storage_dir = os.path.join(os.path.dirname(__file__), "..", "data", "users")
        
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
    
    def get_user_profile(self, user_id: str) -> Dict:
        """
        Get user profile with preferences and history.
        
        Args:
            user_id: Unique user identifier
            
        Returns:
            User profile dictionary
        """
        user_file = self.storage_dir / f"{user_id}.json"
        
        if user_file.exists():
            with open(user_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        else:
            # Create new profile
            default_profile = self._create_default_profile(user_id)
            self.save_user_profile(user_id, default_profile)
            return default_profile
    
    def save_user_profile(self, user_id: str, profile: Dict):
        """
        Save user profile to storage.
        
        Args:
            user_id: Unique user identifier
            profile: Profile dictionary to save
        """
        user_file = self.storage_dir / f"{user_id}.json"
        
        with open(user_file, 'w', encoding='utf-8') as f:
            json.dump(profile, f, indent=2, ensure_ascii=False)
    
    def update_preferences(self, user_id: str, preferences: Dict):
        """
        Update user preferences.
        
        Args:
            user_id: Unique user identifier
            preferences: Dictionary of preferences to update
        """
        profile = self.get_user_profile(user_id)
        profile["preferences"].update(preferences)
        profile["updated_at"] = datetime.now().isoformat()
        self.save_user_profile(user_id, profile)
    
    def add_project_to_history(self, user_id: str, project: Dict):
        """
        Add a project to user's history.
        
        Args:
            user_id: Unique user identifier
            project: Project dictionary with title, year, genre, etc.
        """
        profile = self.get_user_profile(user_id)
        
        if "history" not in profile:
            profile["history"] = {"previous_projects": []}
        
        project["added_at"] = datetime.now().isoformat()
        profile["history"]["previous_projects"].append(project)
        profile["updated_at"] = datetime.now().isoformat()
        
        self.save_user_profile(user_id, profile)
    
    def get_preferences(self, user_id: str) -> Dict:
        """
        Get user preferences only.
        
        Args:
            user_id: Unique user identifier
            
        Returns:
            Preferences dictionary
        """
        profile = self.get_user_profile(user_id)
        return profile.get("preferences", {})
    
    def get_project_history(self, user_id: str) -> List[Dict]:
        """
        Get user's project history.
        
        Args:
            user_id: Unique user identifier
            
        Returns:
            List of previous projects
        """
        profile = self.get_user_profile(user_id)
        return profile.get("history", {}).get("previous_projects", [])
    
    @staticmethod
    def _create_default_profile(user_id: str) -> Dict:
        """Create a default user profile"""
        return {
            "user_id": user_id,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "preferences": {
                "favorite_actors": [],
                "preferred_locations": [],
                "budget_range": "50000-500000",
                "genre_specialty": None,
                "preferred_currency": "USD",
                "typical_shooting_days": 20
            },
            "history": {
                "previous_projects": []
            }
        }


# Global instance
user_memory = UserMemory()
