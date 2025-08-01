#!/usr/bin/env python3
"""
API Management Launcher

Main entry point for the API management system.
"""

import sys
import os
import json
import argparse
import re
from typing import Dict, List, Optional, Tuple
from pathlib import Path


class BaseAgent:
    """Base class for all API management sub-agents."""
    
    def __init__(self, readme_path: str = "README.md"):
        self.readme_path = Path(readme_path)
        self.api_format = {
            'name': '',
            'description': '',
            'auth': '',
            'https': '',
            'cors': '',
            'url': '',
            'postman_collection': ''
        }
        
    def validate_api_entry(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """Validate API entry against contribution guidelines."""
        errors = []
        
        # Check required fields
        required_fields = ['name', 'description', 'auth', 'https', 'cors', 'url']
        for field in required_fields:
            if not api_data.get(field):
                errors.append(f"Missing required field: {field}")
        
        # Validate description length
        if api_data.get('description') and len(api_data['description']) > 100:
            errors.append("Description exceeds 100 characters")
        
        # Validate auth field
        valid_auth = ['OAuth', 'apiKey', 'X-Mashape-Key', 'User-Agent', 'No']
        if api_data.get('auth') and api_data['auth'] not in valid_auth:
            errors.append(f"Invalid auth value. Must be one of: {', '.join(valid_auth)}")
        
        # Validate HTTPS field
        valid_https = ['Yes', 'No']
        if api_data.get('https') and api_data['https'] not in valid_https:
            errors.append(f"Invalid HTTPS value. Must be one of: {', '.join(valid_https)}")
        
        # Validate CORS field
        valid_cors = ['Yes', 'No', 'Unknown']
        if api_data.get('cors') and api_data['cors'] not in valid_cors:
            errors.append(f"Invalid CORS value. Must be one of: {', '.join(valid_cors)}")
        
        # Check API name doesn't end with 'API'
        if api_data.get('name') and api_data['name'].endswith(' API'):
            errors.append("API name should not end with 'API'")
        
        # Check for TLD in name
        if api_data.get('name') and '.' in api_data['name']:
            errors.append("API name should not include TLD (e.g., .com)")
        
        return len(errors) == 0, errors
    
    def format_api_entry(self, api_data: Dict) -> str:
        """Format API data into markdown table row."""
        postman_link = api_data.get('postman_collection', '')
        if postman_link:
            postman_link = f" [Run in Postman]({postman_link})"
        
        return (
            f"| [{api_data['name']}]({api_data['url']}) | "
            f"{api_data['description']} | "
            f"{api_data['auth']} | "
            f"{api_data['https']} | "
            f"{api_data['cors']} | "
            f"{postman_link} |"
        )
    
    def process_claude_request(self, request: str) -> Dict:
        """Process Claude's request for API operations."""
        return {
            "action": "unknown",
            "message": "Base agent - no specific action implemented",
            "data": None
        }


class WeatherAgent(BaseAgent):
    """Specialized agent for weather API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Weather"
    
    def validate_weather_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """Additional validation specific to weather APIs."""
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Weather-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions weather-related terms
        weather_terms = ['weather', 'forecast', 'climate', 'temperature', 'precipitation']
        if not any(term in description for term in weather_terms):
            errors.append("Weather API description should mention weather-related terms")
        
        return len(errors) == 0, errors
    
    def get_weather_api_suggestions(self) -> List[Dict]:
        """Get suggestions for popular weather APIs."""
        return [
            {
                "name": "OpenWeatherMap",
                "description": "Current weather data and forecasts",
                "auth": "apiKey",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://openweathermap.org/api",
                "postman_collection": ""
            },
            {
                "name": "WeatherAPI",
                "description": "Real-time weather data and forecasts",
                "auth": "apiKey", 
                "https": "Yes",
                "cors": "Yes",
                "url": "https://www.weatherapi.com/",
                "postman_collection": ""
            },
            {
                "name": "AccuWeather",
                "description": "Weather forecasts and alerts",
                "auth": "apiKey",
                "https": "Yes", 
                "cors": "Yes",
                "url": "https://developer.accuweather.com/",
                "postman_collection": ""
            }
        ]
    
    def process_claude_request(self, request: str) -> Dict:
        """Process Claude's request for weather API operations."""
        request_lower = request.lower()
        
        if "add" in request_lower and "weather" in request_lower:
            return {
                "action": "add_weather_api",
                "message": "Ready to add weather API. Please provide API details in JSON format.",
                "template": {
                    "name": "API Name",
                    "description": "Weather-related description under 100 chars",
                    "auth": "No|apiKey|OAuth",
                    "https": "Yes|No",
                    "cors": "Yes|No|Unknown", 
                    "url": "https://api-url.com",
                    "postman_collection": "https://postman-collection-url.com (optional)"
                }
            }
        elif "suggest" in request_lower:
            suggestions = self.get_weather_api_suggestions()
            return {
                "action": "suggest_weather_apis",
                "message": f"Found {len(suggestions)} suggested weather APIs",
                "suggestions": suggestions
            }
        elif "validate" in request_lower:
            return {
                "action": "validate_weather_api",
                "message": "Ready to validate weather API data.",
                "validation_method": "validate_weather_api"
            }
        else:
            return {
                "action": "unknown",
                "message": "Unknown request. Available actions: add, validate, suggest",
                "data": None
            }


class CryptoAgent(BaseAgent):
    """Specialized agent for cryptocurrency API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Cryptocurrency"
    
    def validate_crypto_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """Additional validation specific to cryptocurrency APIs."""
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Crypto-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions crypto-related terms
        crypto_terms = ['crypto', 'bitcoin', 'ethereum', 'blockchain', 'defi', 'nft', 'trading']
        if not any(term in description for term in crypto_terms):
            errors.append("Crypto API description should mention cryptocurrency-related terms")
        
        return len(errors) == 0, errors
    
    def get_crypto_api_suggestions(self) -> List[Dict]:
        """Get suggestions for popular cryptocurrency APIs."""
        return [
            {
                "name": "CoinGecko",
                "description": "Cryptocurrency prices and market data",
                "auth": "No",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://www.coingecko.com/en/api",
                "postman_collection": ""
            },
            {
                "name": "CoinMarketCap",
                "description": "Cryptocurrency market data and analytics",
                "auth": "apiKey",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://coinmarketcap.com/api/",
                "postman_collection": ""
            },
            {
                "name": "Binance",
                "description": "Cryptocurrency trading and market data",
                "auth": "apiKey",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://binance-docs.github.io/apidocs/",
                "postman_collection": ""
            }
        ]
    
    def process_claude_request(self, request: str) -> Dict:
        """Process Claude's request for crypto API operations."""
        request_lower = request.lower()
        
        if "add" in request_lower and ("crypto" in request_lower or "blockchain" in request_lower):
            return {
                "action": "add_crypto_api",
                "message": "Ready to add cryptocurrency API. Please provide API details in JSON format.",
                "template": {
                    "name": "Crypto API Name",
                    "description": "Cryptocurrency-related description under 100 chars",
                    "auth": "No|apiKey|OAuth",
                    "https": "Yes|No",
                    "cors": "Yes|No|Unknown",
                    "url": "https://crypto-api-url.com",
                    "postman_collection": "https://postman-collection-url.com (optional)"
                }
            }
        elif "suggest" in request_lower:
            suggestions = self.get_crypto_api_suggestions()
            return {
                "action": "suggest_crypto_apis",
                "message": f"Found {len(suggestions)} suggested cryptocurrency APIs",
                "suggestions": suggestions
            }
        else:
            return {
                "action": "unknown",
                "message": "Unknown request. Available actions: add, suggest",
                "data": None
            }


class SocialAgent(BaseAgent):
    """Specialized agent for social media API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Social"
    
    def validate_social_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """Additional validation specific to social media APIs."""
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Social-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions social-related terms
        social_terms = ['social', 'media', 'network', 'platform', 'sharing', 'community']
        if not any(term in description for term in social_terms):
            errors.append("Social API description should mention social media-related terms")
        
        return len(errors) == 0, errors
    
    def get_social_api_suggestions(self) -> List[Dict]:
        """Get suggestions for popular social media APIs."""
        return [
            {
                "name": "Twitter",
                "description": "Social media posts and user data",
                "auth": "OAuth",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://developer.twitter.com/en/docs",
                "postman_collection": ""
            },
            {
                "name": "Instagram",
                "description": "Photo and video sharing platform data",
                "auth": "OAuth",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://developers.facebook.com/docs/instagram-basic-display-api/",
                "postman_collection": ""
            },
            {
                "name": "LinkedIn",
                "description": "Professional networking and job data",
                "auth": "OAuth",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://developer.linkedin.com/",
                "postman_collection": ""
            }
        ]
    
    def process_claude_request(self, request: str) -> Dict:
        """Process Claude's request for social API operations."""
        request_lower = request.lower()
        
        if "add" in request_lower and "social" in request_lower:
            return {
                "action": "add_social_api",
                "message": "Ready to add social media API. Please provide API details in JSON format.",
                "template": {
                    "name": "Social API Name",
                    "description": "Social media-related description under 100 chars",
                    "auth": "No|apiKey|OAuth",
                    "https": "Yes|No",
                    "cors": "Yes|No|Unknown",
                    "url": "https://social-api-url.com",
                    "postman_collection": "https://postman-collection-url.com (optional)"
                }
            }
        elif "suggest" in request_lower:
            suggestions = self.get_social_api_suggestions()
            return {
                "action": "suggest_social_apis",
                "message": f"Found {len(suggestions)} suggested social media APIs",
                "suggestions": suggestions
            }
        else:
            return {
                "action": "unknown",
                "message": "Unknown request. Available actions: add, suggest",
                "data": None
            }


class FinanceAgent(BaseAgent):
    """Specialized agent for financial API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Finance"
    
    def validate_finance_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """Additional validation specific to financial APIs."""
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Finance-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions finance-related terms
        finance_terms = ['finance', 'banking', 'payment', 'investment', 'money', 'transaction']
        if not any(term in description for term in finance_terms):
            errors.append("Finance API description should mention financial-related terms")
        
        return len(errors) == 0, errors
    
    def get_finance_api_suggestions(self) -> List[Dict]:
        """Get suggestions for popular financial APIs."""
        return [
            {
                "name": "Stripe",
                "description": "Payment processing and financial infrastructure",
                "auth": "apiKey",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://stripe.com/docs/api",
                "postman_collection": ""
            },
            {
                "name": "Plaid",
                "description": "Banking data and payment initiation",
                "auth": "apiKey",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://plaid.com/docs/",
                "postman_collection": ""
            },
            {
                "name": "Yahoo Finance",
                "description": "Stock market data and financial news",
                "auth": "apiKey",
                "https": "Yes",
                "cors": "Yes",
                "url": "https://finance.yahoo.com/apis/",
                "postman_collection": ""
            }
        ]
    
    def process_claude_request(self, request: str) -> Dict:
        """Process Claude's request for finance API operations."""
        request_lower = request.lower()
        
        if "add" in request_lower and "finance" in request_lower:
            return {
                "action": "add_finance_api",
                "message": "Ready to add financial API. Please provide API details in JSON format.",
                "template": {
                    "name": "Finance API Name",
                    "description": "Financial-related description under 100 chars",
                    "auth": "No|apiKey|OAuth",
                    "https": "Yes|No",
                    "cors": "Yes|No|Unknown",
                    "url": "https://finance-api-url.com",
                    "postman_collection": "https://postman-collection-url.com (optional)"
                }
            }
        elif "suggest" in request_lower:
            suggestions = self.get_finance_api_suggestions()
            return {
                "action": "suggest_finance_apis",
                "message": f"Found {len(suggestions)} suggested financial APIs",
                "suggestions": suggestions
            }
        else:
            return {
                "action": "unknown",
                "message": "Unknown request. Available actions: add, suggest",
                "data": None
            }


class SimpleAPIManager:
    """Simplified API manager for testing."""
    
    def __init__(self, workspace_path: str = "."):
        self.workspace_path = Path(workspace_path)
        self.readme_path = self.workspace_path / "README.md"
        
        # Initialize all agents
        self.agents = {
            'weather': WeatherAgent(str(self.readme_path)),
            'crypto': CryptoAgent(str(self.readme_path)),
            'social': SocialAgent(str(self.readme_path)),
            'finance': FinanceAgent(str(self.readme_path))
        }
    
    def setup_cursor_integration(self):
        """Setup Cursor IDE integration."""
        print("🔧 Setting up Cursor integration...")
        
        # Create .cursor directory
        cursor_dir = Path(".cursor")
        cursor_dir.mkdir(exist_ok=True)
        
        # Create basic configs
        api_manager_config = {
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
        
        api_hooks_config = {
            "enabled_hooks": ["weather", "crypto", "social", "finance"],
            "auto_validate": True,
            "auto_format": True,
            "prompt_templates": {}
        }
        
        # Save configs
        with open(cursor_dir / "api_manager.json", 'w') as f:
            json.dump(api_manager_config, f, indent=2)
        
        with open(cursor_dir / "api_hooks.json", 'w') as f:
            json.dump(api_hooks_config, f, indent=2)
        
        print("✅ Cursor integration setup complete!")
        print("📋 Available agents:")
        for agent_name, agent in self.agents.items():
            print(f"  - {agent_name}: {agent.__class__.__name__}")
        
        print("\n🎯 Usage:")
        print("  - Use Claude prompts to manage APIs")
        print("  - Example: 'Add a new weather API called Open-Meteo'")
        print("  - Example: 'Suggest popular crypto APIs'")
        print("  - Example: 'Validate this API data'")
    
    def generate_config(self):
        """Generate Cursor configuration."""
        config = {
            "version": "1.0.0",
            "name": "API Management Hooks",
            "description": "Hooks for managing APIs through Claude prompts",
            "commands": {
                "add_weather_api": {
                    "title": "API Management: Add Weather API",
                    "command": "add_weather_api",
                    "category": "API Management"
                },
                "add_crypto_api": {
                    "title": "API Management: Add Crypto API",
                    "command": "add_crypto_api",
                    "category": "API Management"
                },
                "add_social_api": {
                    "title": "API Management: Add Social API",
                    "command": "add_social_api",
                    "category": "API Management"
                },
                "add_finance_api": {
                    "title": "API Management: Add Finance API",
                    "command": "add_finance_api",
                    "category": "API Management"
                },
                "validate_api": {
                    "title": "API Management: Validate API",
                    "command": "validate_api",
                    "category": "API Management"
                },
                "suggest_apis": {
                    "title": "API Management: Suggest APIs",
                    "command": "suggest_apis",
                    "category": "API Management"
                },
                "list_apis": {
                    "title": "API Management: List APIs",
                    "command": "list_apis",
                    "category": "API Management"
                }
            },
            "keybindings": {
                "ctrl+shift+a": "add_weather_api",
                "ctrl+shift+c": "add_crypto_api", 
                "ctrl+shift+s": "add_social_api",
                "ctrl+shift+f": "add_finance_api",
                "ctrl+shift+v": "validate_api",
                "ctrl+shift+g": "suggest_apis",
                "ctrl+shift+l": "list_apis"
            },
            "settings": {
                "api_management.enabled": True,
                "api_management.auto_validate": True,
                "api_management.auto_format": True
            }
        }
        
        print("🎯 Cursor Integration Configuration:")
        print(json.dumps(config, indent=2))
        
        # Save config to file
        config_file = Path(".cursor") / "api_integration.json"
        config_file.parent.mkdir(exist_ok=True)
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"💾 Configuration saved to {config_file}")
    
    def process_claude_prompt(self, prompt: str):
        """Process a Claude prompt."""
        print(f"🤖 Processing Claude prompt: {prompt}")
        
        prompt_lower = prompt.lower()
        
        # Determine which agent to use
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
            agent = self.agents['weather']  # Default
        
        # Process the request
        response = agent.process_claude_request(prompt)
        
        print(f"🎯 Agent: {agent.__class__.__name__}")
        print(f"Action: {response.get('action', 'unknown')}")
        print(f"Message: {response.get('message', 'No message')}")
        
        if 'suggestions' in response and response['suggestions']:
            print("\n📋 Suggestions:")
            for suggestion in response['suggestions']:
                print(f"  - {suggestion['name']}: {suggestion['description']}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="API Management CLI for public-apis repository",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Setup Cursor integration
  python api_manager.py cursor --setup

  # Generate Cursor configuration
  python api_manager.py cursor --generate-config

  # Process Claude prompt
  python api_manager.py claude --prompt "Add a new weather API called Open-Meteo"
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Cursor integration command
    cursor_parser = subparsers.add_parser('cursor', help='Cursor IDE integration')
    cursor_parser.add_argument('--generate-config', action='store_true', help='Generate Cursor configuration')
    cursor_parser.add_argument('--setup', action='store_true', help='Setup Cursor integration')
    
    # Claude prompt command
    claude_parser = subparsers.add_parser('claude', help='Process Claude prompt')
    claude_parser.add_argument('--prompt', required=True, help='Claude prompt/request')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize API manager
    api_manager = SimpleAPIManager()
    
    try:
        if args.command == 'cursor':
            if args.generate_config:
                api_manager.generate_config()
            elif args.setup:
                api_manager.setup_cursor_integration()
        elif args.command == 'claude':
            api_manager.process_claude_prompt(args.prompt)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main() 