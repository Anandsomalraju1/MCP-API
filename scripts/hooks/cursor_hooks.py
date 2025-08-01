"""
Cursor IDE Hooks

Integration hooks for Cursor IDE to manage APIs through Claude prompts.
"""

import json
import os
from typing import Dict, List, Optional, Any
from pathlib import Path

# Import using relative imports
from ..agents.weather_agent import WeatherAgent
from ..agents.crypto_agent import CryptoAgent
from ..agents.social_agent import SocialAgent
from ..agents.finance_agent import FinanceAgent


class CursorHooks:
    """Cursor IDE integration hooks for API management."""
    
    def __init__(self, workspace_path: str = "."):
        self.workspace_path = Path(workspace_path)
        self.agents = {
            'weather': WeatherAgent(),
            'crypto': CryptoAgent(),
            'social': SocialAgent(),
            'finance': FinanceAgent()
        }
        self.config_file = self.workspace_path / ".cursor" / "api_hooks.json"
        self._load_config()
    
    def _load_config(self):
        """Load Cursor hooks configuration."""
        if self.config_file.exists():
            with open(self.config_file, 'r') as f:
                self.config = json.load(f)
        else:
            self.config = {
                "enabled_hooks": ["weather", "crypto", "social", "finance"],
                "auto_validate": True,
                "auto_format": True,
                "prompt_templates": {}
            }
            self._save_config()
    
    def _save_config(self):
        """Save Cursor hooks configuration."""
        self.config_file.parent.mkdir(exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get_agent_for_category(self, category: str):
        """Get the appropriate agent for a given category."""
        category_lower = category.lower()
        
        if 'weather' in category_lower:
            return self.agents['weather']
        elif 'crypto' in category_lower or 'blockchain' in category_lower:
            return self.agents['crypto']
        elif 'social' in category_lower:
            return self.agents['social']
        elif 'finance' in category_lower:
            return self.agents['finance']
        else:
            # Default to weather agent for unknown categories
            return self.agents['weather']
    
    def process_claude_prompt(self, prompt: str, context: Dict = None) -> Dict:
        """
        Process a Claude prompt and return appropriate agent response.
        
        Args:
            prompt: Claude's prompt/request
            context: Additional context (file paths, selections, etc.)
            
        Returns:
            Dictionary with agent response and actions
        """
        prompt_lower = prompt.lower()
        
        # Determine which agent to use based on prompt content
        agent = None
        
        if any(term in prompt_lower for term in ['weather', 'forecast', 'climate']):
            agent = self.agents['weather']
        elif any(term in prompt_lower for term in ['crypto', 'bitcoin', 'blockchain']):
            agent = self.agents['crypto']
        elif any(term in prompt_lower for term in ['social', 'media', 'twitter', 'facebook']):
            agent = self.agents['social']
        elif any(term in prompt_lower for term in ['finance', 'payment', 'banking']):
            agent = self.agents['finance']
        else:
            # Default to weather agent
            agent = self.agents['weather']
        
        # Process the request through the appropriate agent
        response = agent.process_claude_request(prompt)
        
        # Add Cursor-specific context
        response['cursor_context'] = {
            'workspace_path': str(self.workspace_path),
            'config': self.config,
            'agent_type': agent.__class__.__name__
        }
        
        return response
    
    def create_cursor_commands(self) -> Dict[str, str]:
        """
        Create Cursor IDE commands for API management.
        
        Returns:
            Dictionary of command names and their implementations
        """
        return {
            "add_weather_api": self._create_add_weather_api_command(),
            "add_crypto_api": self._create_add_crypto_api_command(),
            "add_social_api": self._create_add_social_api_command(),
            "add_finance_api": self._create_add_finance_api_command(),
            "validate_api": self._create_validate_api_command(),
            "suggest_apis": self._create_suggest_apis_command(),
            "list_apis": self._create_list_apis_command()
        }
    
    def _create_add_weather_api_command(self) -> str:
        """Create Cursor command for adding weather APIs."""
        return """
# Add Weather API Command
# Usage: Add a new weather API to the repository

import json
from scripts.hooks.cursor_hooks import CursorHooks

def add_weather_api():
    hooks = CursorHooks()
    
    # Get API details from user input
    api_data = {
        "name": input("API Name: "),
        "description": input("Description (under 100 chars): "),
        "auth": input("Auth (No/apiKey/OAuth): "),
        "https": input("HTTPS (Yes/No): "),
        "cors": input("CORS (Yes/No/Unknown): "),
        "url": input("API URL: "),
        "postman_collection": input("Postman Collection URL (optional): ")
    }
    
    # Validate and add the API
    agent = hooks.agents['weather']
    is_valid, errors = agent.validate_weather_api(api_data)
    
    if is_valid:
        # Format and insert the API
        formatted_entry = agent.format_api_entry(api_data)
        print(f"✅ API validated successfully!")
        print(f"Formatted entry: {formatted_entry}")
        return formatted_entry
    else:
        print("❌ Validation errors:")
        for error in errors:
            print(f"  - {error}")
        return None

if __name__ == "__main__":
    add_weather_api()
"""
    
    def _create_add_crypto_api_command(self) -> str:
        """Create Cursor command for adding crypto APIs."""
        return """
# Add Crypto API Command
# Usage: Add a new cryptocurrency API to the repository

import json
from scripts.hooks.cursor_hooks import CursorHooks

def add_crypto_api():
    hooks = CursorHooks()
    
    # Get API details from user input
    api_data = {
        "name": input("API Name: "),
        "description": input("Description (under 100 chars): "),
        "auth": input("Auth (No/apiKey/OAuth): "),
        "https": input("HTTPS (Yes/No): "),
        "cors": input("CORS (Yes/No/Unknown): "),
        "url": input("API URL: "),
        "postman_collection": input("Postman Collection URL (optional): ")
    }
    
    # Validate and add the API
    agent = hooks.agents['crypto']
    is_valid, errors = agent.validate_crypto_api(api_data)
    
    if is_valid:
        # Format and insert the API
        formatted_entry = agent.format_api_entry(api_data)
        print(f"✅ API validated successfully!")
        print(f"Formatted entry: {formatted_entry}")
        return formatted_entry
    else:
        print("❌ Validation errors:")
        for error in errors:
            print(f"  - {error}")
        return None

if __name__ == "__main__":
    add_crypto_api()
"""
    
    def _create_add_social_api_command(self) -> str:
        """Create Cursor command for adding social APIs."""
        return """
# Add Social API Command
# Usage: Add a new social media API to the repository

import json
from scripts.hooks.cursor_hooks import CursorHooks

def add_social_api():
    hooks = CursorHooks()
    
    # Get API details from user input
    api_data = {
        "name": input("API Name: "),
        "description": input("Description (under 100 chars): "),
        "auth": input("Auth (No/apiKey/OAuth): "),
        "https": input("HTTPS (Yes/No): "),
        "cors": input("CORS (Yes/No/Unknown): "),
        "url": input("API URL: "),
        "postman_collection": input("Postman Collection URL (optional): ")
    }
    
    # Validate and add the API
    agent = hooks.agents['social']
    is_valid, errors = agent.validate_social_api(api_data)
    
    if is_valid:
        # Format and insert the API
        formatted_entry = agent.format_api_entry(api_data)
        print(f"✅ API validated successfully!")
        print(f"Formatted entry: {formatted_entry}")
        return formatted_entry
    else:
        print("❌ Validation errors:")
        for error in errors:
            print(f"  - {error}")
        return None

if __name__ == "__main__":
    add_social_api()
"""
    
    def _create_add_finance_api_command(self) -> str:
        """Create Cursor command for adding finance APIs."""
        return """
# Add Finance API Command
# Usage: Add a new financial API to the repository

import json
from scripts.hooks.cursor_hooks import CursorHooks

def add_finance_api():
    hooks = CursorHooks()
    
    # Get API details from user input
    api_data = {
        "name": input("API Name: "),
        "description": input("Description (under 100 chars): "),
        "auth": input("Auth (No/apiKey/OAuth): "),
        "https": input("HTTPS (Yes/No): "),
        "cors": input("CORS (Yes/No/Unknown): "),
        "url": input("API URL: "),
        "postman_collection": input("Postman Collection URL (optional): ")
    }
    
    # Validate and add the API
    agent = hooks.agents['finance']
    is_valid, errors = agent.validate_finance_api(api_data)
    
    if is_valid:
        # Format and insert the API
        formatted_entry = agent.format_api_entry(api_data)
        print(f"✅ API validated successfully!")
        print(f"Formatted entry: {formatted_entry}")
        return formatted_entry
    else:
        print("❌ Validation errors:")
        for error in errors:
            print(f"  - {error}")
        return None

if __name__ == "__main__":
    add_finance_api()
"""
    
    def _create_validate_api_command(self) -> str:
        """Create Cursor command for validating APIs."""
        return """
# Validate API Command
# Usage: Validate API data against contribution guidelines

import json
from scripts.hooks.cursor_hooks import CursorHooks

def validate_api():
    hooks = CursorHooks()
    
    # Get API data from user input
    api_data = {
        "name": input("API Name: "),
        "description": input("Description: "),
        "auth": input("Auth: "),
        "https": input("HTTPS: "),
        "cors": input("CORS: "),
        "url": input("API URL: "),
        "postman_collection": input("Postman Collection URL (optional): ")
    }
    
    # Determine agent type based on description
    agent = hooks.get_agent_for_category(api_data['description'])
    
    # Validate the API
    if hasattr(agent, 'validate_weather_api'):
        is_valid, errors = agent.validate_weather_api(api_data)
    elif hasattr(agent, 'validate_crypto_api'):
        is_valid, errors = agent.validate_crypto_api(api_data)
    elif hasattr(agent, 'validate_social_api'):
        is_valid, errors = agent.validate_social_api(api_data)
    elif hasattr(agent, 'validate_finance_api'):
        is_valid, errors = agent.validate_finance_api(api_data)
    else:
        is_valid, errors = agent.validate_api_entry(api_data)
    
    if is_valid:
        print("✅ API validation passed!")
        formatted_entry = agent.format_api_entry(api_data)
        print(f"Formatted entry: {formatted_entry}")
    else:
        print("❌ Validation errors:")
        for error in errors:
            print(f"  - {error}")
    
    return is_valid

if __name__ == "__main__":
    validate_api()
"""
    
    def _create_suggest_apis_command(self) -> str:
        """Create Cursor command for suggesting APIs."""
        return """
# Suggest APIs Command
# Usage: Get suggestions for popular APIs to add

import json
from scripts.hooks.cursor_hooks import CursorHooks

def suggest_apis():
    hooks = CursorHooks()
    
    category = input("Category (weather/crypto/social/finance): ").lower()
    
    if category in hooks.agents:
        agent = hooks.agents[category]
        
        if hasattr(agent, 'get_weather_api_suggestions'):
            suggestions = agent.get_weather_api_suggestions()
        elif hasattr(agent, 'get_crypto_api_suggestions'):
            suggestions = agent.get_crypto_api_suggestions()
        elif hasattr(agent, 'get_social_api_suggestions'):
            suggestions = agent.get_social_api_suggestions()
        elif hasattr(agent, 'get_finance_api_suggestions'):
            suggestions = agent.get_finance_api_suggestions()
        else:
            suggestions = []
        
        print(f"📋 Suggested {category} APIs:")
        for i, suggestion in enumerate(suggestions, 1):
            print(f"{i}. {suggestion['name']} - {suggestion['description']}")
            print(f"   URL: {suggestion['url']}")
            print(f"   Auth: {suggestion['auth']}")
            print()
    else:
        print("❌ Unknown category. Available: weather, crypto, social, finance")

if __name__ == "__main__":
    suggest_apis()
"""
    
    def _create_list_apis_command(self) -> str:
        """Create Cursor command for listing existing APIs."""
        return """
# List APIs Command
# Usage: List existing APIs in a category

import json
from scripts.hooks.cursor_hooks import CursorHooks

def list_apis():
    hooks = CursorHooks()
    
    category = input("Category (weather/crypto/social/finance): ").lower()
    
    if category in hooks.agents:
        agent = hooks.agents[category]
        response = agent._handle_list_request(f"list {category} apis")
        
        if response['apis']:
            print(f"📋 Existing {category} APIs:")
            for api in response['apis']:
                print(f"  - {api}")
        else:
            print(f"📭 No {category} APIs found in README")
    else:
        print("❌ Unknown category. Available: weather, crypto, social, finance")

if __name__ == "__main__":
    list_apis()
"""
    
    def generate_cursor_config(self) -> Dict:
        """
        Generate Cursor IDE configuration for API management.
        
        Returns:
            Dictionary with Cursor configuration
        """
        commands = self.create_cursor_commands()
        
        config = {
            "version": "1.0.0",
            "name": "API Management Hooks",
            "description": "Hooks for managing APIs through Claude prompts",
            "commands": {},
            "keybindings": {},
            "settings": {
                "api_management.enabled": True,
                "api_management.auto_validate": True,
                "api_management.auto_format": True
            }
        }
        
        # Add commands to config
        for command_name, command_impl in commands.items():
            config["commands"][command_name] = {
                "title": f"API Management: {command_name.replace('_', ' ').title()}",
                "command": command_name,
                "category": "API Management"
            }
        
        # Add keybindings
        config["keybindings"] = {
            "ctrl+shift+a": "add_weather_api",
            "ctrl+shift+c": "add_crypto_api", 
            "ctrl+shift+s": "add_social_api",
            "ctrl+shift+f": "add_finance_api",
            "ctrl+shift+v": "validate_api",
            "ctrl+shift+g": "suggest_apis",
            "ctrl+shift+l": "list_apis"
        }
        
        return config 