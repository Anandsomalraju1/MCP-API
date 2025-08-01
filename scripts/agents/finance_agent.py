"""
Finance Agent for API Management

Specialized agent for handling financial and banking APIs through Claude prompts.
"""

from typing import Dict, List, Tuple
from .base_agent import BaseAgent


class FinanceAgent(BaseAgent):
    """Specialized agent for financial API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Finance"
        self.finance_specific_validation = {
            'services': ['banking', 'payments', 'investments', 'insurance', 'accounting'],
            'data_types': ['transactions', 'balances', 'rates', 'prices', 'reports'],
            'features': ['p2p', 'b2b', 'remittance', 'analytics', 'compliance']
        }
    
    def validate_finance_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """
        Additional validation specific to financial APIs.
        
        Args:
            api_data: Dictionary containing finance API information
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Finance-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions finance-related terms
        finance_terms = ['finance', 'banking', 'payment', 'investment', 'money', 'transaction']
        if not any(term in description for term in finance_terms):
            errors.append("Finance API description should mention financial-related terms")
        
        return len(errors) == 0, errors
    
    def get_finance_api_suggestions(self) -> List[Dict]:
        """
        Get suggestions for popular financial APIs.
        
        Returns:
            List of suggested finance API configurations
        """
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
        """Handle requests to add a new finance API."""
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
            },
            "validation_rules": [
                "Description must mention financial-related terms",
                "Must follow standard API format requirements"
            ]
        }
    
    def _handle_validate_request(self, request: str) -> Dict:
        """Handle requests to validate finance API data."""
        return {
            "action": "validate_finance_api",
            "message": "Ready to validate financial API data.",
            "validation_method": "validate_finance_api",
            "additional_checks": [
                "Financial-specific terminology in description",
                "Standard API format compliance"
            ]
        }
    
    def _handle_suggest_request(self, request: str) -> Dict:
        """Handle requests for finance API suggestions."""
        suggestions = self.get_finance_api_suggestions()
        return {
            "action": "suggest_finance_apis",
            "message": f"Found {len(suggestions)} suggested financial APIs",
            "suggestions": suggestions,
            "note": "These are popular financial APIs that could be added to the repository"
        } 