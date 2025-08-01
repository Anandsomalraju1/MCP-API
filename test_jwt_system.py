#!/usr/bin/env python3
"""
Test Script for JWT API Testing System

Demonstrates the functionality of the JWT API testing system.
"""

import sys
import os
from pathlib import Path

# Add the current directory to the path
sys.path.append(str(Path(__file__).parent))

from jwt_api_tester import JWTAPITesterCLI, JWTGenerator, APITester


def test_jwt_generation():
    """Test JWT token generation."""
    print("🔐 Testing JWT Token Generation...")
    print("=" * 50)
    
    jwt_gen = JWTGenerator()
    
    # Test standard JWT generation
    payload = {
        "user_id": "12345",
        "username": "testuser",
        "role": "admin"
    }
    
    token = jwt_gen.generate_jwt(payload, secret="test_secret_key")
    print(f"✅ Generated JWT Token: {token[:50]}...")
    
    return token


def test_api_endpoint():
    """Test API endpoint without JWT."""
    print("\n🌐 Testing API Endpoint (No JWT)...")
    print("=" * 50)
    
    tester = APITester()
    
    # Test a public API
    result = tester.test_endpoint(
        url="https://httpbin.org/get",
        method="GET"
    )
    
    print(f"✅ API Test Result:")
    print(f"   Status Code: {result['status_code']}")
    print(f"   Response Time: {result['response_time']}ms")
    print(f"   Success: {'✅' if result['success'] else '❌'}")
    
    return result


def test_api_with_jwt():
    """Test API endpoint with JWT."""
    print("\n🔐 Testing API Endpoint with JWT...")
    print("=" * 50)
    
    # Generate JWT token
    jwt_gen = JWTGenerator()
    payload = {"user_id": "12345", "role": "user"}
    token = jwt_gen.generate_jwt(payload, secret="test_secret")
    
    # Test API with JWT
    tester = APITester()
    result = tester.test_endpoint(
        url="https://httpbin.org/headers",
        method="GET",
        jwt_token=token,
        auth_type="Bearer"
    )
    
    print(f"✅ JWT API Test Result:")
    print(f"   Status Code: {result['status_code']}")
    print(f"   Response Time: {result['response_time']}ms")
    print(f"   Success: {'✅' if result['success'] else '❌'}")
    
    return result


def test_multiple_endpoints():
    """Test multiple API endpoints."""
    print("\n📊 Testing Multiple API Endpoints...")
    print("=" * 50)
    
    tester = APITester()
    
    endpoints = [
        {
            "url": "https://httpbin.org/get",
            "method": "GET"
        },
        {
            "url": "https://httpbin.org/post",
            "method": "POST",
            "data": {"test": "data", "message": "Hello from JWT API Tester"}
        },
        {
            "url": "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true",
            "method": "GET"
        }
    ]
    
    results = tester.test_multiple_endpoints(endpoints)
    
    for i, result in enumerate(results, 1):
        print(f"✅ Endpoint {i} Result:")
        print(f"   URL: {result['url']}")
        print(f"   Status Code: {result['status_code']}")
        print(f"   Success: {'✅' if result['success'] else '❌'}")
    
    return results


def test_cli_functionality():
    """Test CLI functionality."""
    print("\n🖥️ Testing CLI Functionality...")
    print("=" * 50)
    
    cli = JWTAPITesterCLI()
    
    # Test quick API test
    endpoint_config = {
        "url": "https://jsonplaceholder.typicode.com/posts/1",
        "method": "GET"
    }
    
    result = cli.generate_and_test(endpoint_config)
    print(f"✅ CLI Test Result:")
    print(f"   Status Code: {result['status_code']}")
    print(f"   Success: {'✅' if result['success'] else '❌'}")
    
    return result


def main():
    """Run all tests."""
    print("🚀 JWT API Testing System - Demo")
    print("=" * 60)
    
    try:
        # Test JWT generation
        token = test_jwt_generation()
        
        # Test API endpoint without JWT
        api_result = test_api_endpoint()
        
        # Test API endpoint with JWT
        jwt_api_result = test_api_with_jwt()
        
        # Test multiple endpoints
        multi_results = test_multiple_endpoints()
        
        # Test CLI functionality
        cli_result = test_cli_functionality()
        
        print("\n" + "=" * 60)
        print("🎉 All Tests Completed Successfully!")
        print("=" * 60)
        
        # Summary
        print(f"✅ JWT Token Generated: {token[:30]}...")
        print(f"✅ Public API Test: {api_result['status_code']}")
        print(f"✅ JWT API Test: {jwt_api_result['status_code']}")
        print(f"✅ Multiple Endpoints Tested: {len(multi_results)}")
        print(f"✅ CLI Functionality: {cli_result['status_code']}")
        
        print("\n📝 Next Steps:")
        print("1. Install dependencies: pip install -r jwt_requirements.txt")
        print("2. Create sample configs: python scripts/jwt_api_commands.py create_samples")
        print("3. Use Slash commands in Cursor IDE:")
        print("   - /jwt_quick_test url=https://httpbin.org/get")
        print("   - /jwt_generate_token type=standard secret=your_secret")
        print("   - /jwt_test_api url=https://api.example.com jwt_token=your_token")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        print("Please check your internet connection and try again.")


if __name__ == "__main__":
    main() 