"""
Weather Agent for API Management

Specialized agent for handling weather-related APIs through Claude prompts.
"""

import json
from typing import Dict, List, Optional, Tuple
from .base_agent import BaseAgent


class WeatherAgent(BaseAgent):
    """Specialized agent for weather API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Weather"
        self.weather_specific_validation = {
            'forecast_types': ['current', 'hourly', 'daily', 'historical'],
            'data_types': ['temperature', 'precipitation', 'wind', 'humidity', 'pressure'],
            'coverage': ['global', 'regional', 'local']
        }
    
    def validate_weather_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """
        Additional validation specific to weather APIs.
        
        Args:
            api_data: Dictionary containing weather API information
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Weather-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions weather-related terms
        weather_terms = ['weather', 'forecast', 'climate', 'temperature', 'precipitation']
        if not any(term in description for term in weather_terms):
            errors.append("Weather API description should mention weather-related terms")
        
        # Check for common weather API patterns
        url = api_data.get('url', '').lower()
        if 'weather' not in url and 'forecast' not in url and 'climate' not in url:
            errors.append("Weather API URL should contain weather-related terms")
        
        return len(errors) == 0, errors
    
    def get_weather_api_suggestions(self) -> List[Dict]:
        """
        Get suggestions for popular weather APIs that could be added.
        
        Returns:
            List of suggested weather API configurations
        """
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
        """
        Process Claude's request for weather API operations.
        
        Args:
            request: Claude's request/instruction
            
        Returns:
            Dictionary with response data and actions
        """
        request_lower = request.lower()
        
        if "add" in request_lower and "weather" in request_lower:
            return self._handle_add_request(request)
        elif "validate" in request_lower:
            return self._handle_validate_request(request)
        elif "suggest" in request_lower:
            return self._handle_suggest_request(request)
        elif "list" in request_lower:
            return self._handle_list_request(request)
        else:
            return {
                "action": "unknown",
                "message": "Unknown request. Available actions: add, validate, suggest, list",
                "data": None
            }
    
    def _handle_add_request(self, request: str) -> Dict:
        """Handle requests to add a new weather API."""
        # Extract API data from request (this would be parsed from Claude's response)
        # For now, return a template response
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
            },
            "validation_rules": [
                "Description must mention weather-related terms",
                "URL should contain weather-related terms",
                "Must follow standard API format requirements"
            ]
        }
    
    def _handle_validate_request(self, request: str) -> Dict:
        """Handle requests to validate weather API data."""
        return {
            "action": "validate_weather_api",
            "message": "Ready to validate weather API data.",
            "validation_method": "validate_weather_api",
            "additional_checks": [
                "Weather-specific terminology in description",
                "Weather-related terms in URL",
                "Standard API format compliance"
            ]
        }
    
    def _handle_suggest_request(self, request: str) -> Dict:
        """Handle requests for weather API suggestions."""
        suggestions = self.get_weather_api_suggestions()
        return {
            "action": "suggest_weather_apis",
            "message": f"Found {len(suggestions)} suggested weather APIs",
            "suggestions": suggestions,
            "note": "These are popular weather APIs that could be added to the repository"
        }
    
    def _handle_list_request(self, request: str) -> Dict:
        """Handle requests to list existing weather APIs."""
        try:
            with open(self.readme_path, 'r') as f:
                content = f.read()
            
            start_line, end_line = self.find_category_section(content, self.category)
            if start_line == -1:
                return {
                    "action": "list_weather_apis",
                    "message": "Weather category not found in README",
                    "apis": []
                }
            
            lines = content.split('\n')
            weather_apis = []
            
            for i in range(start_line + 2, end_line):
                line = lines[i].strip()
                if line.startswith('|') and '[' in line:
                    # Extract API name from markdown link
                    import re
                    match = re.search(r'\[([^\]]+)\]', line)
                    if match:
                        weather_apis.append(match.group(1))
            
            return {
                "action": "list_weather_apis", 
                "message": f"Found {len(weather_apis)} weather APIs",
                "apis": weather_apis
            }
            
        except FileNotFoundError:
            return {
                "action": "list_weather_apis",
                "message": "README.md file not found",
                "apis": []
            }
    
    def get_claude_prompt_template(self) -> str:
        """
        Get the specialized Claude prompt template for weather APIs.
        
        Returns:
            Weather-specific prompt template
        """
        return f"""
You are a WeatherAgent sub-agent for managing weather APIs in the public-apis repository.

Your specialized responsibilities:
1. Validate weather API entries with weather-specific criteria
2. Ensure weather-related terminology in descriptions and URLs
3. Suggest popular weather APIs for addition
4. Maintain weather API category organization

Weather-specific validation rules:
- Description must mention weather-related terms (weather, forecast, climate, temperature, precipitation)
- URL should contain weather-related terms
- API should provide weather data (current, hourly, daily, historical forecasts)

Available actions:
- add_weather_api: Add a new weather API
- validate_weather_api: Validate weather API data with specialized rules
- suggest_weather_apis: Get suggestions for popular weather APIs
- list_weather_apis: List existing weather APIs

Weather API data format:
{{
    "name": "Weather API Name",
    "description": "Weather-related description under 100 chars",
    "auth": "No|apiKey|OAuth",
    "https": "Yes|No",
    "cors": "Yes|No|Unknown",
    "url": "https://weather-api-url.com",
    "postman_collection": "https://postman-collection-url.com" (optional)
}}

Example weather API descriptions:
- "Free weather API with hourly forecasts"
- "Current weather data and 7-day forecasts"
- "Global weather forecasts and historical data"
""" 