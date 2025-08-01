"""
Base Agent Class for API Management

Provides common functionality for all API management sub-agents.
"""

import re
import json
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
        """
        Validate API entry against contribution guidelines.
        
        Args:
            api_data: Dictionary containing API information
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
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
        """
        Format API data into markdown table row.
        
        Args:
            api_data: Dictionary containing API information
            
        Returns:
            Formatted markdown table row
        """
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
    
    def find_category_section(self, content: str, category: str) -> Tuple[int, int]:
        """
        Find the start and end of a category section in the README.
        
        Args:
            content: README content as string
            category: Category name to find
            
        Returns:
            Tuple of (start_line, end_line)
        """
        lines = content.split('\n')
        start_line = -1
        end_line = -1
        
        for i, line in enumerate(lines):
            if line.strip() == f"## {category}":
                start_line = i
                # Find the next section
                for j in range(i + 1, len(lines)):
                    if lines[j].startswith('## ') and lines[j] != f"## {category}":
                        end_line = j
                        break
                if end_line == -1:
                    end_line = len(lines)
                break
        
        return start_line, end_line
    
    def insert_api_in_order(self, content: str, category: str, new_api_entry: str) -> str:
        """
        Insert API entry in alphabetical order within a category.
        
        Args:
            content: README content
            category: Category name
            new_api_entry: New API entry to insert
            
        Returns:
            Updated content with new API entry
        """
        start_line, end_line = self.find_category_section(content, category)
        
        if start_line == -1:
            raise ValueError(f"Category '{category}' not found in README")
        
        lines = content.split('\n')
        
        # Find the table start (line after category header)
        table_start = start_line + 2  # Skip category header and empty line
        
        # Find where to insert the new entry
        insert_line = table_start + 1  # After table header
        
        # Extract API name for comparison
        new_api_name = re.search(r'\[([^\]]+)\]', new_api_entry).group(1)
        
        # Find the correct position in alphabetical order
        for i in range(table_start + 1, end_line):
            line = lines[i].strip()
            if line.startswith('|') and '[' in line:
                existing_api_name = re.search(r'\[([^\]]+)\]', line)
                if existing_api_name:
                    if new_api_name.lower() < existing_api_name.group(1).lower():
                        insert_line = i
                        break
            elif line.startswith('## '):
                break
        
        # Insert the new entry
        lines.insert(insert_line, new_api_entry)
        
        return '\n'.join(lines)
    
    def get_claude_prompt_template(self) -> str:
        """
        Get the Claude prompt template for this agent.
        
        Returns:
            Prompt template string
        """
        return f"""
You are a {self.__class__.__name__} sub-agent for managing APIs in the public-apis repository.

Your responsibilities:
1. Validate API entries against contribution guidelines
2. Format API data correctly
3. Insert APIs in alphabetical order
4. Ensure proper markdown formatting

Available actions:
- validate_api_entry(api_data): Validate API data
- format_api_entry(api_data): Format API data as markdown
- insert_api_in_order(content, category, new_entry): Insert API in README

Please provide API data in the following format:
{{
    "name": "API Name",
    "description": "Brief description under 100 chars",
    "auth": "No|OAuth|apiKey|X-Mashape-Key|User-Agent",
    "https": "Yes|No", 
    "cors": "Yes|No|Unknown",
    "url": "https://api-url.com",
    "postman_collection": "https://postman-collection-url.com" (optional)
}}
"""
    
    def process_claude_request(self, request: str) -> Dict:
        """
        Process a Claude request and return the appropriate response.
        
        Args:
            request: Claude's request/instruction
            
        Returns:
            Dictionary with response data
        """
        # This method will be implemented by subclasses
        raise NotImplementedError("Subclasses must implement process_claude_request") 