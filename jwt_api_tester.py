#!/usr/bin/env python3
"""
JWT API Tester

A comprehensive tool for fetching JWT tokens and testing API endpoints
directly within Cursor IDE terminal.
"""

import json
import requests
import time
import base64
import hmac
import hashlib
from typing import Dict, Optional, Any, List
from datetime import datetime, timedelta
import argparse
import sys
from pathlib import Path
import os


class JWTGenerator:
    """Generate JWT tokens for various authentication scenarios."""
    
    def __init__(self):
        self.secret_key = "your-secret-key-change-this"
        self.algorithm = "HS256"
    
    def generate_jwt(self, payload: Dict, secret: Optional[str] = None, 
                    algorithm: str = "HS256") -> str:
        """Generate a JWT token with the given payload."""
        if secret:
            self.secret_key = secret
        
        # Add standard JWT claims
        now = datetime.utcnow()
        payload.update({
            "iat": int(now.timestamp()),
            "exp": int((now + timedelta(hours=1)).timestamp()),
            "nbf": int(now.timestamp())
        })
        
        # Encode header
        header = {
            "alg": algorithm,
            "typ": "JWT"
        }
        
        # Encode payload and header
        header_b64 = base64.urlsafe_b64encode(
            json.dumps(header, separators=(',', ':')).encode()
        ).decode().rstrip('=')
        
        payload_b64 = base64.urlsafe_b64encode(
            json.dumps(payload, separators=(',', ':')).encode()
        ).decode().rstrip('=')
        
        # Create signature
        message = f"{header_b64}.{payload_b64}"
        signature = hmac.new(
            self.secret_key.encode(),
            message.encode(),
            hashlib.sha256
        ).digest()
        
        signature_b64 = base64.urlsafe_b64encode(signature).decode().rstrip('=')
        
        return f"{header_b64}.{payload_b64}.{signature_b64}"
    
    def generate_auth0_jwt(self, client_id: str, client_secret: str, 
                          audience: str, domain: str) -> str:
        """Generate Auth0 JWT token."""
        payload = {
            "iss": f"https://{domain}/",
            "sub": client_id,
            "aud": audience,
            "scope": "read:data write:data"
        }
        return self.generate_jwt(payload, client_secret)
    
    def generate_firebase_jwt(self, project_id: str, private_key: str, 
                             client_email: str) -> str:
        """Generate Firebase JWT token."""
        payload = {
            "iss": client_email,
            "sub": client_email,
            "aud": f"https://identitytoolkit.googleapis.com/google.identity.identitytoolkit.v1.IdentityToolkit",
            "iat": int(datetime.utcnow().timestamp()),
            "exp": int((datetime.utcnow() + timedelta(hours=1)).timestamp())
        }
        return self.generate_jwt(payload, private_key)


class APITester:
    """Test API endpoints with JWT authentication."""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'JWT-API-Tester/1.0',
            'Content-Type': 'application/json'
        })
        self.jwt_generator = JWTGenerator()
    
    def test_endpoint(self, url: str, method: str = "GET", 
                     headers: Optional[Dict] = None,
                     data: Optional[Dict] = None,
                     jwt_token: Optional[str] = None,
                     auth_type: str = "Bearer") -> Dict:
        """Test an API endpoint with optional JWT authentication."""
        
        # Prepare headers
        request_headers = self.session.headers.copy()
        if headers:
            request_headers.update(headers)
        
        if jwt_token:
            if auth_type.lower() == "bearer":
                request_headers['Authorization'] = f"Bearer {jwt_token}"
            else:
                request_headers['Authorization'] = jwt_token
        
        # Prepare request data
        request_data = None
        if data:
            request_data = json.dumps(data)
        
        # Make request
        try:
            start_time = time.time()
            response = self.session.request(
                method=method.upper(),
                url=url,
                headers=request_headers,
                data=request_data,
                timeout=30
            )
            end_time = time.time()
            
            # Parse response
            try:
                response_data = response.json()
            except json.JSONDecodeError:
                response_data = response.text
            
            return {
                "status_code": response.status_code,
                "response_time": round((end_time - start_time) * 1000, 2),
                "headers": dict(response.headers),
                "data": response_data,
                "success": response.status_code < 400,
                "url": url,
                "method": method.upper(),
                "timestamp": datetime.now().isoformat()
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "status_code": None,
                "response_time": None,
                "headers": {},
                "data": str(e),
                "success": False,
                "url": url,
                "method": method.upper(),
                "timestamp": datetime.now().isoformat(),
                "error": str(e)
            }
    
    def test_multiple_endpoints(self, endpoints: List[Dict]) -> List[Dict]:
        """Test multiple endpoints in sequence."""
        results = []
        for endpoint in endpoints:
            result = self.test_endpoint(
                url=endpoint['url'],
                method=endpoint.get('method', 'GET'),
                headers=endpoint.get('headers'),
                data=endpoint.get('data'),
                jwt_token=endpoint.get('jwt_token'),
                auth_type=endpoint.get('auth_type', 'Bearer')
            )
            results.append(result)
        return results


class JWTAPITesterCLI:
    """Command-line interface for JWT API testing."""
    
    def __init__(self):
        self.tester = APITester()
        self.jwt_generator = JWTGenerator()
    
    def print_result(self, result: Dict):
        """Pretty print API test result."""
        print("\n" + "="*60)
        print(f"API Test Result - {result['method']} {result['url']}")
        print("="*60)
        
        print(f"Status Code: {result['status_code']}")
        print(f"Response Time: {result['response_time']}ms")
        print(f"Success: {'✅' if result['success'] else '❌'}")
        print(f"Timestamp: {result['timestamp']}")
        
        if result.get('error'):
            print(f"\nError: {result['error']}")
        else:
            print(f"\nResponse Headers:")
            for key, value in result['headers'].items():
                print(f"  {key}: {value}")
            
            print(f"\nResponse Data:")
            if isinstance(result['data'], dict):
                print(json.dumps(result['data'], indent=2))
            else:
                print(result['data'])
        
        print("="*60)
    
    def generate_and_test(self, endpoint_config: Dict):
        """Generate JWT and test endpoint."""
        # Generate JWT if needed
        jwt_token = None
        if endpoint_config.get('generate_jwt'):
            jwt_config = endpoint_config['jwt_config']
            jwt_type = jwt_config.get('type', 'standard')
            
            if jwt_type == 'auth0':
                jwt_token = self.jwt_generator.generate_auth0_jwt(
                    client_id=jwt_config['client_id'],
                    client_secret=jwt_config['client_secret'],
                    audience=jwt_config['audience'],
                    domain=jwt_config['domain']
                )
            elif jwt_type == 'firebase':
                jwt_token = self.jwt_generator.generate_firebase_jwt(
                    project_id=jwt_config['project_id'],
                    private_key=jwt_config['private_key'],
                    client_email=jwt_config['client_email']
                )
            else:
                jwt_token = self.jwt_generator.generate_jwt(
                    payload=jwt_config.get('payload', {}),
                    secret=jwt_config.get('secret'),
                    algorithm=jwt_config.get('algorithm', 'HS256')
                )
            
            print(f"Generated JWT Token: {jwt_token[:50]}...")
        
        # Test endpoint
        result = self.tester.test_endpoint(
            url=endpoint_config['url'],
            method=endpoint_config.get('method', 'GET'),
            headers=endpoint_config.get('headers'),
            data=endpoint_config.get('data'),
            jwt_token=jwt_token,
            auth_type=endpoint_config.get('auth_type', 'Bearer')
        )
        
        self.print_result(result)
        return result
    
    def run_from_config(self, config_file: str):
        """Run tests from a configuration file."""
        try:
            with open(config_file, 'r') as f:
                config = json.load(f)
            
            print(f"Running tests from config: {config_file}")
            print(f"Total endpoints to test: {len(config['endpoints'])}")
            
            results = []
            for i, endpoint in enumerate(config['endpoints'], 1):
                print(f"\nTesting endpoint {i}/{len(config['endpoints'])}")
                result = self.generate_and_test(endpoint)
                results.append(result)
            
            # Summary
            successful = sum(1 for r in results if r['success'])
            print(f"\n{'='*60}")
            print(f"Test Summary: {successful}/{len(results)} successful")
            print(f"{'='*60}")
            
        except FileNotFoundError:
            print(f"Config file not found: {config_file}")
        except json.JSONDecodeError:
            print(f"Invalid JSON in config file: {config_file}")


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(description="JWT API Tester")
    parser.add_argument("--config", help="Configuration file path")
    parser.add_argument("--url", help="API endpoint URL")
    parser.add_argument("--method", default="GET", help="HTTP method")
    parser.add_argument("--jwt", help="JWT token to use")
    parser.add_argument("--generate-jwt", action="store_true", 
                       help="Generate JWT token")
    parser.add_argument("--jwt-config", help="JWT configuration JSON")
    
    args = parser.parse_args()
    
    cli = JWTAPITesterCLI()
    
    if args.config:
        cli.run_from_config(args.config)
    elif args.url:
        endpoint_config = {
            "url": args.url,
            "method": args.method,
            "jwt_token": args.jwt
        }
        
        if args.generate_jwt and args.jwt_config:
            endpoint_config["generate_jwt"] = True
            endpoint_config["jwt_config"] = json.loads(args.jwt_config)
        
        cli.generate_and_test(endpoint_config)
    else:
        print("Please provide either --config or --url argument")
        print("Use --help for more information")


if __name__ == "__main__":
    main() 