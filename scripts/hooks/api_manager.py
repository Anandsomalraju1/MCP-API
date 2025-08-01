"""
API Manager

Main coordinator for API management operations through Claude prompts and Cursor IDE.
"""

import json
import os
from typing import Dict, List, Optional, Any, Tuple
from pathlib import Path

# Import using relative imports
from .cursor_hooks import CursorHooks
from ..agents.weather_agent import WeatherAgent
from ..agents.crypto_agent import CryptoAgent
from ..agents.social_agent import SocialAgent
from ..agents.finance_agent import FinanceAgent


class APIManager:
    """Main API management coordinator."""
    
    def __init__(self, workspace_path: str = "."):
        self.workspace_path = Path(workspace_path)
        self.readme_path = self.workspace_path / "README.md"
        self.cursor_hooks = CursorHooks(workspace_path)
        
        # Initialize all agents
        self.agents = {
            'weather': WeatherAgent(str(self.readme_path)),
            'crypto': CryptoAgent(str(self.readme_path)),
            'social': SocialAgent(str(self.readme_path)),
            'finance': FinanceAgent(str(self.readme_path))
        }
        
        # Load configuration
        self.config = self._load_config()
    
    def _load_config(self) -> Dict:
        """Load API manager configuration."""
        config_path = self.workspace_path / ".cursor" / "api_manager.json"
        
        if config_path.exists():
            with open(config_path, 'r') as f:
                return json.load(f)
        else:
            config = {
                "auto_backup": True,
                "validation_strict": True,
                "format_on_save": True,
                "categories": {
                    "weather": {"enabled": True, "agent": "WeatherAgent"},
                    "crypto": {"enabled": True, "agent": "CryptoAgent"},
                    "social": {"enabled": True, "agent": "SocialAgent"},
                    "finance": {"enabled": True, "agent": "FinanceAgent"}
                }
            }
            self._save_config(config)
            return config
    
    def _save_config(self, config: Dict = None):
        """Save API manager configuration."""
        if config is None:
            config = self.config
            
        config_path = self.workspace_path / ".cursor" / "api_manager.json"
        config_path.parent.mkdir(exist_ok=True)
        
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
    
    def process_claude_request(self, request: str, context: Dict = None) -> Dict:
        """
        Process a Claude request and coordinate with appropriate agents.
        
        Args:
            request: Claude's request/instruction
            context: Additional context (file paths, selections, etc.)
            
        Returns:
            Dictionary with coordinated response and actions
        """
        # Use Cursor hooks to determine the appropriate agent
        response = self.cursor_hooks.process_claude_request(request, context)
        
        # Add API manager context
        response['api_manager'] = {
            'workspace_path': str(self.workspace_path),
            'readme_path': str(self.readme_path),
            'config': self.config,
            'available_agents': list(self.agents.keys())
        }
        
        return response
    
    def add_api(self, api_data: Dict, category: str = None) -> Tuple[bool, str, List[str]]:
        """
        Add a new API to the repository.
        
        Args:
            api_data: Dictionary containing API information
            category: API category (auto-detected if None)
            
        Returns:
            Tuple of (success, message, errors)
        """
        # Auto-detect category if not provided
        if category is None:
            category = self._detect_category(api_data)
        
        # Get the appropriate agent
        agent = self.agents.get(category.lower())
        if not agent:
            return False, f"Unknown category: {category}", []
        
        # Validate the API
        if hasattr(agent, f'validate_{category.lower()}_api'):
            validation_method = getattr(agent, f'validate_{category.lower()}_api')
            is_valid, errors = validation_method(api_data)
        else:
            is_valid, errors = agent.validate_api_entry(api_data)
        
        if not is_valid:
            return False, "API validation failed", errors
        
        # Format the API entry
        formatted_entry = agent.format_api_entry(api_data)
        
        # Read current README content
        try:
            with open(self.readme_path, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            return False, "README.md file not found", []
        
        # Insert the API in alphabetical order
        try:
            updated_content = agent.insert_api_in_order(content, agent.category, formatted_entry)
        except ValueError as e:
            return False, str(e), []
        
        # Backup current README if enabled
        if self.config.get('auto_backup', True):
            self._backup_readme()
        
        # Write updated content
        try:
            with open(self.readme_path, 'w') as f:
                f.write(updated_content)
        except Exception as e:
            return False, f"Failed to write README: {str(e)}", []
        
        return True, f"Successfully added {api_data['name']} to {agent.category} category", []
    
    def validate_api(self, api_data: Dict, category: str = None) -> Tuple[bool, List[str]]:
        """
        Validate API data against contribution guidelines.
        
        Args:
            api_data: Dictionary containing API information
            category: API category (auto-detected if None)
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        # Auto-detect category if not provided
        if category is None:
            category = self._detect_category(api_data)
        
        # Get the appropriate agent
        agent = self.agents.get(category.lower())
        if not agent:
            return False, [f"Unknown category: {category}"]
        
        # Validate the API
        if hasattr(agent, f'validate_{category.lower()}_api'):
            validation_method = getattr(agent, f'validate_{category.lower()}_api')
            return validation_method(api_data)
        else:
            return agent.validate_api_entry(api_data)
    
    def suggest_apis(self, category: str) -> List[Dict]:
        """
        Get API suggestions for a specific category.
        
        Args:
            category: API category
            
        Returns:
            List of suggested API configurations
        """
        agent = self.agents.get(category.lower())
        if not agent:
            return []
        
        if hasattr(agent, f'get_{category.lower()}_api_suggestions'):
            suggestion_method = getattr(agent, f'get_{category.lower()}_api_suggestions')
            return suggestion_method()
        else:
            return []
    
    def list_apis(self, category: str) -> List[str]:
        """
        List existing APIs in a category.
        
        Args:
            category: API category
            
        Returns:
            List of API names
        """
        agent = self.agents.get(category.lower())
        if not agent:
            return []
        
        try:
            with open(self.readme_path, 'r') as f:
                content = f.read()
        except FileNotFoundError:
            return []
        
        response = agent._handle_list_request(f"list {category} apis")
        return response.get('apis', [])
    
    def _detect_category(self, api_data: Dict) -> str:
        """
        Auto-detect API category based on description and URL.
        
        Args:
            api_data: Dictionary containing API information
            
        Returns:
            Detected category name
        """
        description = api_data.get('description', '').lower()
        url = api_data.get('url', '').lower()
        
        # Weather detection
        weather_terms = ['weather', 'forecast', 'climate', 'temperature', 'precipitation']
        if any(term in description for term in weather_terms) or any(term in url for term in weather_terms):
            return 'weather'
        
        # Crypto detection
        crypto_terms = ['crypto', 'bitcoin', 'ethereum', 'blockchain', 'defi', 'nft']
        if any(term in description for term in crypto_terms) or any(term in url for term in crypto_terms):
            return 'crypto'
        
        # Social detection
        social_terms = ['social', 'media', 'network', 'platform', 'sharing']
        if any(term in description for term in social_terms) or any(term in url for term in social_terms):
            return 'social'
        
        # Finance detection
        finance_terms = ['finance', 'banking', 'payment', 'investment', 'money']
        if any(term in description for term in finance_terms) or any(term in url for term in finance_terms):
            return 'finance'
        
        # Default to weather
        return 'weather'
    
    def _backup_readme(self):
        """Create a backup of the current README file."""
        backup_path = self.workspace_path / "README.md.backup"
        try:
            with open(self.readme_path, 'r') as src, open(backup_path, 'w') as dst:
                dst.write(src.read())
        except Exception as e:
            print(f"Warning: Failed to backup README: {e}")
    
    def get_claude_prompt_template(self) -> str:
        """
        Get the main Claude prompt template for API management.
        
        Returns:
            Main prompt template string
        """
        return """
You are an API Management Assistant for the public-apis repository.

Your capabilities:
1. Add new APIs to appropriate categories
2. Validate API entries against contribution guidelines
3. Suggest popular APIs for different categories
4. List existing APIs in categories
5. Auto-detect API categories based on content

Available categories:
- Weather: Weather, forecast, climate APIs
- Crypto: Cryptocurrency, blockchain, DeFi APIs  
- Social: Social media, networking APIs
- Finance: Financial, banking, payment APIs

API data format:
{
    "name": "API Name",
    "description": "Brief description under 100 chars",
    "auth": "No|apiKey|OAuth|X-Mashape-Key|User-Agent",
    "https": "Yes|No",
    "cors": "Yes|No|Unknown",
    "url": "https://api-url.com",
    "postman_collection": "https://postman-collection-url.com" (optional)
}

Available actions:
- add_api(api_data, category): Add new API
- validate_api(api_data, category): Validate API data
- suggest_apis(category): Get API suggestions
- list_apis(category): List existing APIs

I can help you manage APIs through Claude prompts and integrate with Cursor IDE for seamless workflow.
"""
    
    def generate_cursor_integration(self) -> Dict:
        """
        Generate Cursor IDE integration configuration.
        
        Returns:
            Dictionary with Cursor integration config
        """
        return {
            "cursor_config": self.cursor_hooks.generate_cursor_config(),
            "api_manager_config": self.config,
            "available_commands": list(self.cursor_hooks.create_cursor_commands().keys()),
            "setup_instructions": [
                "1. Copy the cursor_config to your Cursor settings",
                "2. Use keyboard shortcuts for quick API management",
                "3. Use Claude prompts for natural language API operations",
                "4. Enable auto-validation and formatting in config"
            ]
        } 