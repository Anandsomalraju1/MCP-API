#!/usr/bin/env python3
"""
JWT API Commands for Cursor IDE

Handles custom Slash commands for JWT token generation and API testing.
"""

import sys
import os
import json
import subprocess
from pathlib import Path
from typing import Dict, Any, Optional

# Add the parent directory to the path to import jwt_api_tester
sys.path.append(str(Path(__file__).parent.parent))

from jwt_api_tester import JWTAPITesterCLI, JWTGenerator, APITester


class JWTCommandHandler:
    """Handle JWT API testing commands from Cursor IDE."""
    
    def __init__(self):
        self.cli = JWTAPITesterCLI()
        self.jwt_generator = JWTGenerator()
        self.tester = APITester()
        self.config_dir = Path(__file__).parent.parent / "configs"
        self.config_dir.mkdir(exist_ok=True)
    
    def handle_jwt_test_api(self, args: Dict[str, Any]) -> str:
        """Handle /jwt_test_api command."""
        url = args.get('url')
        method = args.get('method', 'GET')
        jwt_token = args.get('jwt_token')
        headers = args.get('headers', {})
        data = args.get('data')
        
        if not url:
            return "❌ Error: URL is required for API testing"
        
        endpoint_config = {
            "url": url,
            "method": method,
            "headers": headers,
            "data": data,
            "jwt_token": jwt_token
        }
        
        result = self.cli.generate_and_test(endpoint_config)
        
        # Save result to file
        result_file = self.config_dir / f"api_test_result_{int(result['timestamp'].split('T')[0].replace('-', ''))}.json"
        with open(result_file, 'w') as f:
            json.dump(result, f, indent=2)
        
        return f"✅ API test completed. Result saved to {result_file}"
    
    def handle_jwt_generate_token(self, args: Dict[str, Any]) -> str:
        """Handle /jwt_generate_token command."""
        token_type = args.get('type', 'standard')
        payload_str = args.get('payload', '{}')
        secret = args.get('secret')
        algorithm = args.get('algorithm', 'HS256')
        
        # Parse payload if it's a string
        try:
            if isinstance(payload_str, str):
                import json
                payload = json.loads(payload_str)
            else:
                payload = payload_str
        except json.JSONDecodeError:
            payload = {}
        
        try:
            if token_type == 'auth0':
                jwt_token = self.jwt_generator.generate_auth0_jwt(
                    client_id=args['client_id'],
                    client_secret=args['client_secret'],
                    audience=args['audience'],
                    domain=args['domain']
                )
            elif token_type == 'firebase':
                jwt_token = self.jwt_generator.generate_firebase_jwt(
                    project_id=args['project_id'],
                    private_key=args['private_key'],
                    client_email=args['client_email']
                )
            else:
                jwt_token = self.jwt_generator.generate_jwt(
                    payload=payload,
                    secret=secret,
                    algorithm=algorithm
                )
            
            # Save token to file
            token_file = self.config_dir / f"jwt_token_{token_type}_{int(datetime.now().timestamp())}.txt"
            with open(token_file, 'w') as f:
                f.write(jwt_token)
            
            return f"✅ JWT token generated successfully!\nToken: {jwt_token[:50]}...\nSaved to: {token_file}"
            
        except Exception as e:
            return f"❌ Error generating JWT token: {str(e)}"
    
    def handle_jwt_test_multiple(self, args: Dict[str, Any]) -> str:
        """Handle /jwt_test_multiple command."""
        config_file = args.get('config_file')
        
        if not config_file:
            return "❌ Error: Configuration file path is required"
        
        try:
            self.cli.run_from_config(config_file)
            return "✅ Multiple API tests completed successfully"
        except Exception as e:
            return f"❌ Error running multiple API tests: {str(e)}"
    
    def handle_jwt_auth0_test(self, args: Dict[str, Any]) -> str:
        """Handle /jwt_auth0_test command."""
        url = args.get('url')
        if not url:
            return "❌ Error: URL is required for Auth0 API testing"
        
        endpoint_config = {
            "url": url,
            "method": args.get('method', 'GET'),
            "generate_jwt": True,
            "jwt_config": {
                "type": "auth0",
                "client_id": args.get('client_id'),
                "client_secret": args.get('client_secret'),
                "audience": args.get('audience'),
                "domain": args.get('domain')
            }
        }
        
        result = self.cli.generate_and_test(endpoint_config)
        return f"✅ Auth0 JWT API test completed with status: {result['status_code']}"
    
    def handle_jwt_firebase_test(self, args: Dict[str, Any]) -> str:
        """Handle /jwt_firebase_test command."""
        url = args.get('url')
        if not url:
            return "❌ Error: URL is required for Firebase API testing"
        
        endpoint_config = {
            "url": url,
            "method": args.get('method', 'GET'),
            "generate_jwt": True,
            "jwt_config": {
                "type": "firebase",
                "project_id": args.get('project_id'),
                "private_key": args.get('private_key'),
                "client_email": args.get('client_email')
            }
        }
        
        result = self.cli.generate_and_test(endpoint_config)
        return f"✅ Firebase JWT API test completed with status: {result['status_code']}"
    
    def handle_jwt_quick_test(self, args: Dict[str, Any]) -> str:
        """Handle /jwt_quick_test command."""
        url = args.get('url', 'https://httpbin.org/get')
        method = args.get('method', 'GET')
        
        endpoint_config = {
            "url": url,
            "method": method
        }
        
        result = self.cli.generate_and_test(endpoint_config)
        return f"✅ Quick API test completed with status: {result['status_code']}"


def create_sample_configs():
    """Create sample configuration files for testing."""
    config_dir = Path(__file__).parent.parent / "configs"
    config_dir.mkdir(exist_ok=True)
    
    # Sample API test configuration
    sample_config = {
        "name": "Sample API Tests",
        "description": "Sample configuration for testing multiple API endpoints",
        "endpoints": [
            {
                "name": "HTTPBin GET",
                "url": "https://httpbin.org/get",
                "method": "GET",
                "description": "Test basic GET request"
            },
            {
                "name": "HTTPBin POST",
                "url": "https://httpbin.org/post",
                "method": "POST",
                "data": {"test": "data", "message": "Hello from JWT API Tester"},
                "description": "Test POST request with JSON data"
            },
            {
                "name": "Weather API",
                "url": "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true",
                "method": "GET",
                "description": "Test public weather API"
            },
            {
                "name": "JSONPlaceholder Posts",
                "url": "https://jsonplaceholder.typicode.com/posts/1",
                "method": "GET",
                "description": "Test JSONPlaceholder API"
            }
        ]
    }
    
    with open(config_dir / "sample_api_tests.json", 'w') as f:
        json.dump(sample_config, f, indent=2)
    
    # Sample JWT configuration
    jwt_config = {
        "name": "Sample JWT Config",
        "description": "Sample JWT token generation configuration",
        "jwt_types": {
            "standard": {
                "payload": {
                    "user_id": "12345",
                    "username": "testuser",
                    "role": "user"
                },
                "secret": "your-secret-key-here",
                "algorithm": "HS256"
            },
            "auth0": {
                "client_id": "your-auth0-client-id",
                "client_secret": "your-auth0-client-secret",
                "audience": "https://your-api.com",
                "domain": "your-domain.auth0.com"
            },
            "firebase": {
                "project_id": "your-firebase-project-id",
                "private_key": "your-firebase-private-key",
                "client_email": "your-service-account@project.iam.gserviceaccount.com"
            }
        }
    }
    
    with open(config_dir / "sample_jwt_config.json", 'w') as f:
        json.dump(jwt_config, f, indent=2)


def main():
    """Main entry point for command handling."""
    if len(sys.argv) < 2:
        print("Usage: python jwt_api_commands.py <command> [args...]")
        sys.exit(1)
    
    command = sys.argv[1]
    args = {}
    
    # Parse additional arguments
    for arg in sys.argv[2:]:
        if '=' in arg:
            key, value = arg.split('=', 1)
            args[key] = value
        else:
            args[arg] = True
    
    handler = JWTCommandHandler()
    
    # Route commands
    if command == "jwt_test_api":
        result = handler.handle_jwt_test_api(args)
    elif command == "jwt_generate_token":
        result = handler.handle_jwt_generate_token(args)
    elif command == "jwt_test_multiple":
        result = handler.handle_jwt_test_multiple(args)
    elif command == "jwt_auth0_test":
        result = handler.handle_jwt_auth0_test(args)
    elif command == "jwt_firebase_test":
        result = handler.handle_jwt_firebase_test(args)
    elif command == "jwt_quick_test":
        result = handler.handle_jwt_quick_test(args)
    elif command == "create_samples":
        create_sample_configs()
        result = "✅ Sample configuration files created in configs/ directory"
    else:
        result = f"❌ Unknown command: {command}"
    
    print(result)


if __name__ == "__main__":
    from datetime import datetime
    main() 