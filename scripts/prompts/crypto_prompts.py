"""
Crypto API Prompt Templates

Pre-defined prompts for managing cryptocurrency APIs through Claude.
"""


class CryptoPrompts:
    """Cryptocurrency API prompt templates."""
    
    @staticmethod
    def add_crypto_api_prompt():
        """Prompt for adding a new cryptocurrency API."""
        return """
You are a CryptoAgent sub-agent. I want to add a new cryptocurrency API to the public-apis repository.

Please help me add a crypto API with the following details:
- Name: {name}
- Description: {description}
- Auth: {auth}
- HTTPS: {https}
- CORS: {cors}
- URL: {url}
- Postman Collection: {postman_collection}

Please:
1. Validate the API data against crypto-specific criteria
2. Ensure the description mentions cryptocurrency-related terms
3. Format the entry correctly for the markdown table
4. Insert it in alphabetical order in the Cryptocurrency section

Respond with the validation results and formatted entry.
"""
    
    @staticmethod
    def suggest_crypto_apis_prompt():
        """Prompt for suggesting cryptocurrency APIs."""
        return """
You are a CryptoAgent sub-agent. I need suggestions for popular cryptocurrency APIs that could be added to the repository.

Please suggest crypto APIs that:
1. Have free tiers or are completely free
2. Provide cryptocurrency data (prices, market cap, trading, etc.)
3. Have good documentation
4. Are actively maintained
5. Support major cryptocurrencies

For each suggestion, provide:
- API name
- Brief description (under 100 chars)
- Authentication type
- HTTPS support
- CORS support
- API URL
- Any notable features

Focus on APIs that would be valuable for developers building crypto applications.
""" 