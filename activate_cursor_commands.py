#!/usr/bin/env python3
"""
Activation Script for JWT API Testing Slash Commands in Cursor IDE

This script registers the JWT API testing commands as Slash commands in Cursor IDE.
"""

import os
import sys
import json
import subprocess
from pathlib import Path


def create_cursor_commands():
    """Create Cursor commands configuration."""
    print("🔧 Creating Cursor Slash commands configuration...")
    
    # Create .cursor directory if it doesn't exist
    cursor_dir = Path(".cursor")
    cursor_dir.mkdir(exist_ok=True)
    
    # Create commands.json file
    commands_config = {
        "version": "1.0.0",
        "name": "JWT API Testing Commands",
        "description": "Slash commands for JWT token generation and API testing",
        "commands": {
            "jwt_quick_test": {
                "title": "Quick API Test",
                "description": "Quick test of a public API endpoint",
                "command": "python scripts/jwt_api_commands.py jwt_quick_test",
                "category": "API Testing",
                "args": {
                    "url": {
                        "type": "string",
                        "description": "API endpoint URL to test",
                        "default": "https://httpbin.org/get"
                    },
                    "method": {
                        "type": "string",
                        "description": "HTTP method",
                        "default": "GET"
                    }
                }
            },
            "jwt_test_api": {
                "title": "JWT API Test",
                "description": "Test an API endpoint with JWT authentication",
                "command": "python scripts/jwt_api_commands.py jwt_test_api",
                "category": "API Testing",
                "args": {
                    "url": {
                        "type": "string",
                        "description": "API endpoint URL to test",
                        "required": True
                    },
                    "method": {
                        "type": "string",
                        "description": "HTTP method (GET, POST, PUT, DELETE)",
                        "default": "GET"
                    },
                    "jwt_token": {
                        "type": "string",
                        "description": "JWT token for authentication"
                    }
                }
            },
            "jwt_generate_token": {
                "title": "Generate JWT Token",
                "description": "Generate a JWT token for API authentication",
                "command": "python scripts/jwt_api_commands.py jwt_generate_token",
                "category": "API Testing",
                "args": {
                    "type": {
                        "type": "string",
                        "description": "JWT token type (standard, auth0, firebase)",
                        "default": "standard"
                    },
                    "secret": {
                        "type": "string",
                        "description": "Secret key for JWT signing"
                    },
                    "payload": {
                        "type": "string",
                        "description": "JWT payload data (JSON string)"
                    }
                }
            },
            "jwt_test_multiple": {
                "title": "Test Multiple APIs",
                "description": "Test multiple API endpoints from configuration file",
                "command": "python scripts/jwt_api_commands.py jwt_test_multiple",
                "category": "API Testing",
                "args": {
                    "config_file": {
                        "type": "string",
                        "description": "Path to configuration file with API endpoints",
                        "default": "configs/sample_api_tests.json"
                    }
                }
            }
        }
    }
    
    with open(cursor_dir / "commands.json", "w") as f:
        json.dump(commands_config, f, indent=2)
    
    print("✅ Cursor commands configuration created!")


def create_slash_commands_file():
    """Create a file that defines the Slash commands for Cursor."""
    print("📝 Creating Slash commands definition file...")
    
    slash_commands = """# JWT API Testing Slash Commands for Cursor IDE

## Available Commands

### /jwt_quick_test
Quick test of a public API endpoint.

**Usage:**
```
/jwt_quick_test url=https://httpbin.org/get
/jwt_quick_test url=https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true
```

### /jwt_test_api
Test an API endpoint with JWT authentication.

**Usage:**
```
/jwt_test_api url=https://api.example.com/protected jwt_token=your_jwt_token
/jwt_test_api url=https://api.example.com/data method=POST data={"key": "value"}
```

### /jwt_generate_token
Generate a JWT token for API authentication.

**Usage:**
```
/jwt_generate_token type=standard secret=my_secret payload={"user_id": "12345"}
/jwt_generate_token type=auth0 client_id=abc123 client_secret=xyz789 audience=https://api.example.com domain=myapp.auth0.com
```

### /jwt_test_multiple
Test multiple API endpoints from configuration file.

**Usage:**
```
/jwt_test_multiple config_file=configs/sample_api_tests.json
```

## Keyboard Shortcuts

- `Ctrl+Shift+Q`: Quick API Test
- `Ctrl+Shift+J`: JWT API Test
- `Ctrl+Shift+T`: Generate JWT Token
- `Ctrl+Shift+M`: Test Multiple APIs

## How to Use

1. **In Cursor IDE:**
   - Type `/` followed by the command name
   - Example: `/jwt_quick_test`
   - Add parameters as needed

2. **Command Palette:**
   - Press `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows/Linux)
   - Type the command name
   - Select and execute

3. **Keyboard Shortcuts:**
   - Use the keyboard shortcuts for quick access

## Examples

### Quick API Test
```
/jwt_quick_test url=https://httpbin.org/get
```

### Generate JWT Token
```
/jwt_generate_token type=standard secret=my_secret_key payload={"user_id": "12345", "role": "admin"}
```

### Test API with JWT
```
/jwt_test_api url=https://api.example.com/protected jwt_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Test Multiple APIs
```
/jwt_test_multiple config_file=configs/sample_api_tests.json
```

## Configuration Files

The system uses configuration files in the `configs/` directory:
- `sample_api_tests.json` - Sample API test configuration
- `sample_jwt_config.json` - Sample JWT configuration

## Results

All test results are automatically saved to the `configs/` directory with timestamps.
"""
    
    with open("CURSOR_SLASH_COMMANDS.md", "w") as f:
        f.write(slash_commands)
    
    print("✅ Slash commands documentation created!")


def test_commands():
    """Test that the commands work correctly."""
    print("🧪 Testing Slash commands...")
    
    try:
        # Test quick test command
        result = subprocess.run([
            sys.executable, "scripts/jwt_api_commands.py", "jwt_quick_test",
            "url=https://httpbin.org/get"
        ], check=True, capture_output=True, text=True)
        
        if "Status Code: 200" in result.stdout:
            print("✅ Slash commands are working correctly!")
            return True
        else:
            print("❌ Slash commands test failed!")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Slash commands test failed: {e}")
        return False


def main():
    """Main activation function."""
    print("🚀 Activating JWT API Testing Slash Commands for Cursor IDE")
    print("=" * 60)
    
    # Check if we're in the right directory
    if not Path("jwt_api_tester.py").exists():
        print("❌ Error: jwt_api_tester.py not found. Please run this script from the project root.")
        return False
    
    # Create Cursor commands configuration
    create_cursor_commands()
    
    # Create Slash commands documentation
    create_slash_commands_file()
    
    # Test the commands
    if test_commands():
        print("\n" + "=" * 60)
        print("🎉 Slash commands activated successfully!")
        print("=" * 60)
        print("\n📋 Next Steps:")
        print("1. Restart Cursor IDE to load the new Slash commands")
        print("2. Use the Slash commands in Cursor:")
        print("   - Type '/jwt_quick_test' in any file")
        print("   - Use the command palette: Cmd+Shift+P")
        print("   - Use keyboard shortcuts: Ctrl+Shift+Q")
        print("\n🔧 Available Slash Commands:")
        print("   - /jwt_quick_test - Quick API test")
        print("   - /jwt_test_api - Test API with JWT")
        print("   - /jwt_generate_token - Generate JWT token")
        print("   - /jwt_test_multiple - Test multiple APIs")
        print("\n📚 Documentation:")
        print("   - CURSOR_SLASH_COMMANDS.md - Slash commands guide")
        print("   - JWT_API_TESTING_README.md - Complete documentation")
        print("   - JWT_USAGE_EXAMPLES.md - Quick examples")
    else:
        print("❌ Slash commands activation failed. Please check the output above.")
    
    print("=" * 60)
    return True


if __name__ == "__main__":
    main() 