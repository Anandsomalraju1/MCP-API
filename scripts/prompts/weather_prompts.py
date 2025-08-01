"""
Weather API Prompt Templates

Pre-defined prompts for managing weather APIs through Claude.
"""


class WeatherPrompts:
    """Weather API prompt templates."""
    
    @staticmethod
    def add_weather_api_prompt():
        """Prompt for adding a new weather API."""
        return """
You are a WeatherAgent sub-agent. I want to add a new weather API to the public-apis repository.

Please help me add a weather API with the following details:
- Name: {name}
- Description: {description}
- Auth: {auth}
- HTTPS: {https}
- CORS: {cors}
- URL: {url}
- Postman Collection: {postman_collection}

Please:
1. Validate the API data against weather-specific criteria
2. Ensure the description mentions weather-related terms
3. Format the entry correctly for the markdown table
4. Insert it in alphabetical order in the Weather section

Respond with the validation results and formatted entry.
"""
    
    @staticmethod
    def suggest_weather_apis_prompt():
        """Prompt for suggesting weather APIs."""
        return """
You are a WeatherAgent sub-agent. I need suggestions for popular weather APIs that could be added to the repository.

Please suggest weather APIs that:
1. Have free tiers or are completely free
2. Provide current weather data and/or forecasts
3. Have good documentation
4. Are actively maintained

For each suggestion, provide:
- API name
- Brief description (under 100 chars)
- Authentication type
- HTTPS support
- CORS support
- API URL
- Any notable features

Focus on APIs that would be valuable for developers building weather applications.
"""
    
    @staticmethod
    def validate_weather_api_prompt():
        """Prompt for validating weather API data."""
        return """
You are a WeatherAgent sub-agent. I need to validate weather API data against the contribution guidelines.

Please validate this weather API data:
{api_data}

Check for:
1. Required fields (name, description, auth, https, cors, url)
2. Description length (under 100 chars)
3. Valid auth values (No, apiKey, OAuth, X-Mashape-Key, User-Agent)
4. Valid HTTPS values (Yes, No)
5. Valid CORS values (Yes, No, Unknown)
6. Weather-specific terminology in description
7. No TLD in API name
8. API name doesn't end with 'API'

Respond with validation results and any errors found.
"""
    
    @staticmethod
    def weather_api_analysis_prompt():
        """Prompt for analyzing weather API features."""
        return """
You are a WeatherAgent sub-agent. Analyze this weather API and provide insights:

API: {api_name}
URL: {api_url}

Please analyze:
1. What weather data does it provide? (current, hourly, daily, historical)
2. What geographic coverage does it offer? (global, regional, local)
3. What data types are available? (temperature, precipitation, wind, humidity, pressure)
4. What are the rate limits and pricing?
5. How good is the documentation?
6. What are the main use cases?
7. How does it compare to other weather APIs?

Provide a comprehensive analysis to help determine if this API should be added to the repository.
"""
    
    @staticmethod
    def weather_api_comparison_prompt():
        """Prompt for comparing weather APIs."""
        return """
You are a WeatherAgent sub-agent. Compare these weather APIs:

{api_list}

For each API, evaluate:
1. Data coverage and accuracy
2. Ease of use and documentation
3. Rate limits and pricing
4. API features and capabilities
5. Developer experience
6. Community support

Provide a comparison table and recommendations for which APIs would be most valuable to add to the repository.
""" 