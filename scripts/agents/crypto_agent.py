"""
Crypto Agent for API Management

Specialized agent for handling cryptocurrency and blockchain APIs through Claude prompts.
"""

from typing import Dict, List, Tuple
from .base_agent import BaseAgent


class CryptoAgent(BaseAgent):
    """Specialized agent for cryptocurrency API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Cryptocurrency"
        self.crypto_specific_validation = {
            'data_types': ['price', 'market_cap', 'volume', 'transactions', 'blocks'],
            'networks': ['bitcoin', 'ethereum', 'binance', 'polygon', 'solana'],
            'features': ['trading', 'staking', 'defi', 'nft', 'smart_contracts']
        }
    
    def validate_crypto_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """
        Additional validation specific to cryptocurrency APIs.
        
        Args:
            api_data: Dictionary containing crypto API information
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Crypto-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions crypto-related terms
        crypto_terms = ['crypto', 'bitcoin', 'ethereum', 'blockchain', 'defi', 'nft', 'trading']
        if not any(term in description for term in crypto_terms):
            errors.append("Crypto API description should mention cryptocurrency-related terms")
        
        return len(errors) == 0, errors
    
    def get_crypto_api_suggestions(self) -> List[Dict]:
        """
        Get suggestions for popular cryptocurrency APIs.
        
        Returns:
            List of suggested crypto API configurations
        """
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
            return self._handle_add_request(request)
        elif "validate" in request_lower:
            return self._handle_validate_request(request)
        elif "suggest" in request_lower:
            return self._handle_suggest_request(request)
        else:
            return {
                "action": "unknown",
                "message": "Unknown request. Available actions: add, validate, suggest",
                "data": None
            }
    
    def _handle_add_request(self, request: str) -> Dict:
        """Handle requests to add a new crypto API."""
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
            },
            "validation_rules": [
                "Description must mention cryptocurrency-related terms",
                "Must follow standard API format requirements"
            ]
        }
    
    def _handle_validate_request(self, request: str) -> Dict:
        """Handle requests to validate crypto API data."""
        return {
            "action": "validate_crypto_api",
            "message": "Ready to validate cryptocurrency API data.",
            "validation_method": "validate_crypto_api",
            "additional_checks": [
                "Cryptocurrency-specific terminology in description",
                "Standard API format compliance"
            ]
        }
    
    def _handle_suggest_request(self, request: str) -> Dict:
        """Handle requests for crypto API suggestions."""
        suggestions = self.get_crypto_api_suggestions()
        return {
            "action": "suggest_crypto_apis",
            "message": f"Found {len(suggestions)} suggested cryptocurrency APIs",
            "suggestions": suggestions,
            "note": "These are popular cryptocurrency APIs that could be added to the repository"
        } 