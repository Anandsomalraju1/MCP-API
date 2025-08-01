"""
Social Agent for API Management

Specialized agent for handling social media and networking APIs through Claude prompts.
"""

from typing import Dict, List, Tuple
from .base_agent import BaseAgent


class SocialAgent(BaseAgent):
    """Specialized agent for social media API management."""
    
    def __init__(self, readme_path: str = "README.md"):
        super().__init__(readme_path)
        self.category = "Social"
        self.social_specific_validation = {
            'platforms': ['twitter', 'facebook', 'instagram', 'linkedin', 'youtube', 'tiktok'],
            'features': ['posts', 'comments', 'likes', 'shares', 'messaging', 'profiles'],
            'data_types': ['user_data', 'content', 'analytics', 'engagement']
        }
    
    def validate_social_api(self, api_data: Dict) -> Tuple[bool, List[str]]:
        """
        Additional validation specific to social media APIs.
        
        Args:
            api_data: Dictionary containing social API information
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        is_valid, errors = self.validate_api_entry(api_data)
        
        # Social-specific validations
        description = api_data.get('description', '').lower()
        
        # Check if description mentions social-related terms
        social_terms = ['social', 'media', 'network', 'platform', 'sharing', 'community']
        if not any(term in description for term in social_terms):
            errors.append("Social API description should mention social media-related terms")
        
        return len(errors) == 0, errors
    
    def get_social_api_suggestions(self) -> List[Dict]:
        """
        Get suggestions for popular social media APIs.
        
        Returns:
            List of suggested social API configurations
        """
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
        """Handle requests to add a new social API."""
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
            },
            "validation_rules": [
                "Description must mention social media-related terms",
                "Must follow standard API format requirements"
            ]
        }
    
    def _handle_validate_request(self, request: str) -> Dict:
        """Handle requests to validate social API data."""
        return {
            "action": "validate_social_api",
            "message": "Ready to validate social media API data.",
            "validation_method": "validate_social_api",
            "additional_checks": [
                "Social media-specific terminology in description",
                "Standard API format compliance"
            ]
        }
    
    def _handle_suggest_request(self, request: str) -> Dict:
        """Handle requests for social API suggestions."""
        suggestions = self.get_social_api_suggestions()
        return {
            "action": "suggest_social_apis",
            "message": f"Found {len(suggestions)} suggested social media APIs",
            "suggestions": suggestions,
            "note": "These are popular social media APIs that could be added to the repository"
        } 