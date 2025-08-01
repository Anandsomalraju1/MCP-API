"""
Finance API Prompt Templates

Pre-defined prompts for managing financial APIs through Claude.
"""


class FinancePrompts:
    """Financial API prompt templates."""
    
    @staticmethod
    def add_finance_api_prompt():
        """Prompt for adding a new financial API."""
        return """
You are a FinanceAgent sub-agent. I want to add a new financial API to the public-apis repository.

Please help me add a finance API with the following details:
- Name: {name}
- Description: {description}
- Auth: {auth}
- HTTPS: {https}
- CORS: {cors}
- URL: {url}
- Postman Collection: {postman_collection}

Please:
1. Validate the API data against finance-specific criteria
2. Ensure the description mentions financial-related terms
3. Format the entry correctly for the markdown table
4. Insert it in alphabetical order in the Finance section

Respond with the validation results and formatted entry.
"""
    
    @staticmethod
    def suggest_finance_apis_prompt():
        """Prompt for suggesting financial APIs."""
        return """
You are a FinanceAgent sub-agent. I need suggestions for popular financial APIs that could be added to the repository.

Please suggest finance APIs that:
1. Have free tiers or are completely free
2. Provide financial data (payments, banking, investments, etc.)
3. Have good documentation
4. Are actively maintained
5. Support major financial services

For each suggestion, provide:
- API name
- Brief description (under 100 chars)
- Authentication type
- HTTPS support
- CORS support
- API URL
- Any notable features

Focus on APIs that would be valuable for developers building financial applications.
""" 