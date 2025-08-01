#!/usr/bin/env python3
"""
Setup Script for JWT API Testing Integration with Cursor IDE

This script sets up the complete JWT API testing system for use with Cursor IDE.
"""

import os
import sys
import json
import subprocess
from pathlib import Path


def install_dependencies():
    """Install required Python dependencies."""
    print("📦 Installing Python dependencies...")
    
    try:
        subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "jwt_requirements.txt"
        ], check=True, capture_output=True, text=True)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False


def create_cursor_integration():
    """Create Cursor IDE integration files."""
    print("🔧 Setting up Cursor IDE integration...")
    
    cursor_dir = Path(".cursor")
    cursor_dir.mkdir(exist_ok=True)
    
    # Create main integration file
    integration_config = {
        "version": "1.0.0",
        "name": "JWT API Testing Integration",
        "description": "Complete JWT API testing system for Cursor IDE",
        "commands": {
            "jwt_test_api": {
                "title": "JWT API Test",
                "command": "jwt_test_api",
                "category": "API Testing",
                "description": "Test an API endpoint with JWT authentication"
            },
            "jwt_generate_token": {
                "title": "Generate JWT Token",
                "command": "jwt_generate_token",
                "category": "API Testing",
                "description": "Generate a JWT token for API authentication"
            },
            "jwt_test_multiple": {
                "title": "Test Multiple APIs",
                "command": "jwt_test_multiple",
                "category": "API Testing",
                "description": "Test multiple API endpoints from configuration"
            },
            "jwt_auth0_test": {
                "title": "Auth0 JWT Test",
                "command": "jwt_auth0_test",
                "category": "API Testing",
                "description": "Generate Auth0 JWT and test API endpoint"
            },
            "jwt_firebase_test": {
                "title": "Firebase JWT Test",
                "command": "jwt_firebase_test",
                "category": "API Testing",
                "description": "Generate Firebase JWT and test API endpoint"
            },
            "jwt_quick_test": {
                "title": "Quick API Test",
                "command": "jwt_quick_test",
                "category": "API Testing",
                "description": "Quick test of a public API endpoint"
            }
        },
        "keybindings": {
            "ctrl+shift+j": "jwt_test_api",
            "ctrl+shift+t": "jwt_generate_token",
            "ctrl+shift+m": "jwt_test_multiple",
            "ctrl+shift+a": "jwt_auth0_test",
            "ctrl+shift+f": "jwt_firebase_test",
            "ctrl+shift+q": "jwt_quick_test"
        },
        "settings": {
            "jwt_api_testing.enabled": True,
            "jwt_api_testing.auto_save_results": True,
            "jwt_api_testing.default_timeout": 30,
            "jwt_api_testing.show_headers": True,
            "jwt_api_testing.pretty_print": True
        }
    }
    
    with open(cursor_dir / "jwt_integration.json", "w") as f:
        json.dump(integration_config, f, indent=2)
    
    print("✅ Cursor integration files created!")


def create_sample_configs():
    """Create sample configuration files."""
    print("📝 Creating sample configuration files...")
    
    config_dir = Path("configs")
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
    
    with open(config_dir / "sample_api_tests.json", "w") as f:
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
    
    with open(config_dir / "sample_jwt_config.json", "w") as f:
        json.dump(jwt_config, f, indent=2)
    
    print("✅ Sample configuration files created!")


def test_system():
    """Test the JWT API testing system."""
    print("🧪 Testing the JWT API testing system...")
    
    try:
        result = subprocess.run([
            sys.executable, "test_jwt_system.py"
        ], check=True, capture_output=True, text=True)
        
        if "All Tests Completed Successfully" in result.stdout:
            print("✅ System test passed!")
            return True
        else:
            print("❌ System test failed!")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ System test failed: {e}")
        return False


def create_usage_examples():
    """Create usage examples file."""
    print("📚 Creating usage examples...")
    
    examples = """# JWT API Testing System - Usage Examples

## Quick Start Examples

### 1. Test a Public API
```bash
/jwt_quick_test url=https://httpbin.org/get
```

### 2. Generate a JWT Token
```bash
/jwt_generate_token type=standard secret=my_secret_key payload='{"user_id": "12345"}'
```

### 3. Test API with JWT
```bash
/jwt_test_api url=https://api.example.com/protected jwt_token=your_jwt_token
```

### 4. Test Multiple APIs
```bash
/jwt_test_multiple config_file=configs/sample_api_tests.json
```

### 5. Auth0 Integration
```bash
/jwt_auth0_test url=https://api.example.com/protected client_id=abc123 client_secret=xyz789 audience=https://api.example.com domain=myapp.auth0.com
```

### 6. Firebase Integration
```bash
/jwt_firebase_test url=https://api.example.com/firebase project_id=my-project private_key=your_private_key client_email=service@project.iam.gserviceaccount.com
```

## Keyboard Shortcuts

- `Ctrl+Shift+J`: JWT API Test
- `Ctrl+Shift+T`: Generate JWT Token
- `Ctrl+Shift+M`: Test Multiple APIs
- `Ctrl+Shift+A`: Auth0 JWT Test
- `Ctrl+Shift+F`: Firebase JWT Test
- `Ctrl+Shift+Q`: Quick API Test

## Configuration Files

### API Test Configuration (configs/sample_api_tests.json)
```json
{
  "name": "Sample API Tests",
  "endpoints": [
    {
      "name": "HTTPBin GET",
      "url": "https://httpbin.org/get",
      "method": "GET"
    }
  ]
}
```

### JWT Configuration (configs/sample_jwt_config.json)
```json
{
  "name": "Sample JWT Config",
  "jwt_types": {
    "standard": {
      "payload": {"user_id": "12345"},
      "secret": "your-secret-key"
    }
  }
}
```

## Features

- 🔐 JWT Token Generation (Standard, Auth0, Firebase)
- 🌐 API Endpoint Testing with Authentication
- 📊 Comprehensive Response Analysis
- 💾 Auto-save Results and Tokens
- 🚀 Cursor IDE Integration
- ⌨️ Keyboard Shortcuts
- 📝 Configuration File Support

## File Structure

```
public-apis-master/
├── jwt_api_tester.py              # Main JWT API testing module
├── scripts/jwt_api_commands.py    # Cursor command handlers
├── .cursor/                       # Cursor integration files
├── configs/                       # Configuration files
├── test_jwt_system.py            # System test script
└── JWT_API_TESTING_README.md     # Complete documentation
```

Happy API Testing! 🚀
"""
    
    with open("JWT_USAGE_EXAMPLES.md", "w") as f:
        f.write(examples)
    
    print("✅ Usage examples created!")


def main():
    """Main setup function."""
    print("🚀 Setting up JWT API Testing System for Cursor IDE")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("jwt_api_tester.py").exists():
        print("❌ Error: jwt_api_tester.py not found. Please run this script from the project root.")
        return False
    
    success = True
    
    # Install dependencies
    if not install_dependencies():
        success = False
    
    # Create Cursor integration
    create_cursor_integration()
    
    # Create sample configs
    create_sample_configs()
    
    # Test the system
    if not test_system():
        success = False
    
    # Create usage examples
    create_usage_examples()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 Setup completed successfully!")
        print("\n📋 Next Steps:")
        print("1. Restart Cursor IDE to load the new commands")
        print("2. Use the Slash commands in Cursor:")
        print("   - /jwt_quick_test url=https://httpbin.org/get")
        print("   - /jwt_generate_token type=standard secret=your_secret")
        print("3. Check the documentation:")
        print("   - JWT_API_TESTING_README.md (complete guide)")
        print("   - JWT_USAGE_EXAMPLES.md (quick examples)")
        print("\n🔧 Available Commands:")
        print("   - /jwt_test_api - Test API with JWT")
        print("   - /jwt_generate_token - Generate JWT token")
        print("   - /jwt_test_multiple - Test multiple APIs")
        print("   - /jwt_auth0_test - Auth0 JWT test")
        print("   - /jwt_firebase_test - Firebase JWT test")
        print("   - /jwt_quick_test - Quick API test")
    else:
        print("❌ Setup completed with errors. Please check the output above.")
    
    print("=" * 60)
    return success


if __name__ == "__main__":
    main() 