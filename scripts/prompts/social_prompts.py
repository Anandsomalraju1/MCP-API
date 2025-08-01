"""
Social API Prompt Templates

Pre-defined prompts for managing social media APIs through Claude.
"""


class SocialPrompts:
    """Social media API prompt templates."""
    
    @staticmethod
    def add_social_api_prompt():
        """Prompt for adding a new social media API."""
        return """
You are a SocialAgent sub-agent. I want to add a new social media API to the public-apis repository.

Please help me add a social API with the following details:
- Name: {name}
- Description: {description}
- Auth: {auth}
- HTTPS: {https}
- CORS: {cors}
- URL: {url}
- Postman Collection: {postman_collection}

Please:
1. Validate the API data against social-specific criteria
2. Ensure the description mentions social media-related terms
3. Format the entry correctly for the markdown table
4. Insert it in alphabetical order in the Social section

Respond with the validation results and formatted entry.
"""
    
    @staticmethod
    def suggest_social_apis_prompt():
        """Prompt for suggesting social media APIs."""
        return """
You are a SocialAgent sub-agent. I need suggestions for popular social media APIs that could be added to the repository.

Please suggest social APIs that:
1. Have free tiers or are completely free
2. Provide social media data (posts, users, analytics, etc.)
3. Have good documentation
4. Are actively maintained
5. Support major social platforms

For each suggestion, provide:
- API name
- Brief description (under 100 chars)
- Authentication type
- HTTPS support
- CORS support
- API URL
- Any notable features

Focus on APIs that would be valuable for developers building social media applications.
""" 