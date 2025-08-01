# JWT API Testing System - Usage Examples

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
