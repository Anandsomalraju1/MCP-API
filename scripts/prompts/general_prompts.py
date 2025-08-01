"""
General API Prompt Templates

General-purpose prompts for API management tasks.
"""


class GeneralPrompts:
    """General API prompt templates."""
    
    @staticmethod
    def add_api_prompt():
        """General prompt for adding any API."""
        return """
You are an API Management Assistant. I want to add a new API to the public-apis repository.

Please help me add an API with the following details:
- Name: {name}
- Description: {description}
- Auth: {auth}
- HTTPS: {https}
- CORS: {cors}
- URL: {url}
- Postman Collection: {postman_collection}

Please:
1. Auto-detect the appropriate category based on the description and URL
2. Validate the API data against contribution guidelines
3. Ensure category-specific requirements are met
4. Format the entry correctly for the markdown table
5. Insert it in alphabetical order in the appropriate section

Respond with:
- Detected category
- Validation results
- Formatted entry
- Any recommendations
"""
    
    @staticmethod
    def validate_api_prompt():
        """General prompt for validating any API."""
        return """
You are an API Management Assistant. I need to validate API data against the contribution guidelines.

Please validate this API data:
{api_data}

Check for:
1. Required fields (name, description, auth, https, cors, url)
2. Description length (under 100 chars)
3. Valid auth values (No, apiKey, OAuth, X-Mashape-Key, User-Agent)
4. Valid HTTPS values (Yes, No)
5. Valid CORS values (Yes, No, Unknown)
6. Category-specific terminology in description
7. No TLD in API name
8. API name doesn't end with 'API'
9. Proper markdown formatting

Respond with validation results and any errors found.
"""
    
    @staticmethod
    def suggest_apis_prompt():
        """General prompt for suggesting APIs."""
        return """
You are an API Management Assistant. I need suggestions for popular APIs in the {category} category.

Please suggest APIs that:
1. Have free tiers or are completely free
2. Have good documentation
3. Are actively maintained
4. Provide valuable functionality for developers
5. Follow the repository's contribution guidelines

For each suggestion, provide:
- API name
- Brief description (under 100 chars)
- Authentication type
- HTTPS support
- CORS support
- API URL
- Any notable features

Focus on APIs that would be valuable for developers building applications in this category.
"""
    
    @staticmethod
    def api_analysis_prompt():
        """General prompt for analyzing API features."""
        return """
You are an API Management Assistant. Analyze this API and provide insights:

API: {api_name}
Category: {category}
URL: {api_url}

Please analyze:
1. What data/services does it provide?
2. What are the main features and capabilities?
3. What are the rate limits and pricing?
4. How good is the documentation?
5. What are the main use cases?
6. How does it compare to similar APIs?
7. Is it suitable for the public-apis repository?

Provide a comprehensive analysis to help determine if this API should be added to the repository.
"""
    
    @staticmethod
    def category_detection_prompt():
        """Prompt for detecting API category."""
        return """
You are an API Management Assistant. I need to determine the appropriate category for this API:

Name: {name}
Description: {description}
URL: {url}

Available categories:
- Weather: Weather, forecast, climate APIs
- Crypto: Cryptocurrency, blockchain, DeFi APIs
- Social: Social media, networking APIs
- Finance: Financial, banking, payment APIs
- Animals: Animal-related APIs
- Anime: Anime and manga APIs
- Anti-Malware: Security and malware APIs
- Art & Design: Creative and design APIs
- Authentication: Auth and security APIs
- Books: Book and literature APIs
- Business: Business and commerce APIs
- Calendar: Calendar and scheduling APIs
- Cloud Storage: File sharing and storage APIs
- Development: Developer tools and utilities
- Dictionaries: Language and dictionary APIs
- Documents: Document and productivity APIs
- Email: Email and communication APIs
- Entertainment: Media and entertainment APIs
- Environment: Environmental and sustainability APIs
- Events: Event and ticketing APIs
- Food & Drink: Food and beverage APIs
- Games: Gaming and entertainment APIs
- Geocoding: Location and mapping APIs
- Government: Government and public data APIs
- Health: Health and medical APIs
- Jobs: Job and career APIs
- Machine Learning: AI and ML APIs
- Music: Music and audio APIs
- News: News and media APIs
- Open Data: Open data and datasets
- Open Source: Open source project APIs
- Patent: Patent and intellectual property APIs
- Personality: Personality and psychology APIs
- Phone: Phone and communication APIs
- Photography: Photo and image APIs
- Programming: Programming and development APIs
- Science: Scientific and research APIs
- Security: Security and privacy APIs
- Shopping: E-commerce and retail APIs
- Sports: Sports and fitness APIs
- Test Data: Testing and mock data APIs
- Text Analysis: Text processing and NLP APIs
- Tracking: Package and shipment tracking APIs
- Transportation: Transport and logistics APIs
- URL Shorteners: URL shortening services
- Vehicle: Automotive and vehicle APIs
- Video: Video and streaming APIs

Based on the API details, determine the most appropriate category and explain your reasoning.
"""
    
    @staticmethod
    def format_api_entry_prompt():
        """Prompt for formatting API entries."""
        return """
You are an API Management Assistant. I need to format this API data into a proper markdown table entry:

{api_data}

Please format it as a markdown table row following this structure:
| [API Name](URL) | Description | Auth | HTTPS | CORS | Postman Collection |

Requirements:
1. API name should be a markdown link to the URL
2. Description should be under 100 characters
3. Postman collection should be a markdown link if provided
4. All fields should be properly formatted
5. Follow the exact table structure

Respond with the formatted markdown table row.
""" 