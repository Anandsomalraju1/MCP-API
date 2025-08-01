# JWT API Testing System for Cursor IDE

A comprehensive JWT token generation and API endpoint testing system that integrates directly with Cursor IDE through custom Slash commands. This system allows you to generate JWT tokens and test API endpoints without leaving your IDE, eliminating the need for external tools like Postman.

## Features

- 🔐 **JWT Token Generation**: Generate JWT tokens for various authentication scenarios
- 🌐 **API Endpoint Testing**: Test API endpoints with JWT authentication
- 🚀 **Cursor IDE Integration**: Custom Slash commands for seamless workflow
- 📊 **Comprehensive Results**: Detailed response analysis with timing and status
- 💾 **Auto-save Results**: Automatically save test results and tokens
- 🔧 **Multiple JWT Types**: Support for standard, Auth0, and Firebase JWT tokens
- 📝 **Configuration Files**: Test multiple endpoints from JSON configuration files

## Installation

1. **Install Dependencies**:
   ```bash
   pip install -r jwt_requirements.txt
   ```

2. **Setup Cursor Integration**:
   The system automatically creates the necessary Cursor configuration files in the `.cursor/` directory.

3. **Create Sample Configurations**:
   ```bash
   python scripts/jwt_api_commands.py create_samples
   ```

## Available Commands

### 1. JWT API Test (`/jwt_test_api`)
Test an API endpoint with JWT authentication.

**Usage**:
```
/jwt_test_api url=https://api.example.com/data method=GET jwt_token=your_jwt_token
```

**Parameters**:
- `url` (required): API endpoint URL to test
- `method`: HTTP method (GET, POST, PUT, DELETE) - defaults to GET
- `jwt_token`: JWT token for authentication
- `headers`: Additional HTTP headers (JSON object)
- `data`: Request body data for POST/PUT requests (JSON object)

### 2. Generate JWT Token (`/jwt_generate_token`)
Generate a JWT token for API authentication.

**Usage**:
```
/jwt_generate_token type=standard secret=your_secret_key payload='{"user_id": "12345"}'
```

**Parameters**:
- `type`: JWT token type (standard, auth0, firebase) - defaults to standard
- `payload`: JWT payload data (JSON object)
- `secret`: Secret key for JWT signing
- `algorithm`: JWT signing algorithm - defaults to HS256

### 3. Test Multiple APIs (`/jwt_test_multiple`)
Test multiple API endpoints from a configuration file.

**Usage**:
```
/jwt_test_multiple config_file=configs/sample_api_tests.json
```

**Parameters**:
- `config_file` (required): Path to configuration file with API endpoints

### 4. Auth0 JWT Test (`/jwt_auth0_test`)
Generate Auth0 JWT and test API endpoint.

**Usage**:
```
/jwt_auth0_test url=https://api.example.com/protected client_id=your_client_id client_secret=your_secret audience=https://api.example.com domain=your-domain.auth0.com
```

**Parameters**:
- `url` (required): API endpoint URL to test
- `client_id` (required): Auth0 client ID
- `client_secret` (required): Auth0 client secret
- `audience` (required): Auth0 audience
- `domain` (required): Auth0 domain
- `method`: HTTP method - defaults to GET

### 5. Firebase JWT Test (`/jwt_firebase_test`)
Generate Firebase JWT and test API endpoint.

**Usage**:
```
/jwt_firebase_test url=https://api.example.com/firebase project_id=your_project_id private_key=your_private_key client_email=your_service_account@project.iam.gserviceaccount.com
```

**Parameters**:
- `url` (required): API endpoint URL to test
- `project_id` (required): Firebase project ID
- `private_key` (required): Firebase private key
- `client_email` (required): Firebase service account email
- `method`: HTTP method - defaults to GET

### 6. Quick API Test (`/jwt_quick_test`)
Quick test of a public API endpoint.

**Usage**:
```
/jwt_quick_test url=https://httpbin.org/get method=GET
```

**Parameters**:
- `url`: API endpoint URL to test - defaults to https://httpbin.org/get
- `method`: HTTP method - defaults to GET

## Configuration Files

### API Test Configuration
Create a JSON file with multiple API endpoints to test:

```json
{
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
    }
  ]
}
```

### JWT Configuration
Create a JSON file with JWT token generation settings:

```json
{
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
    }
  }
}
```

## Examples

### Example 1: Test a Public API
```bash
# Quick test of a public weather API
/jwt_quick_test url=https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true
```

### Example 2: Generate and Use JWT Token
```bash
# Generate a JWT token
/jwt_generate_token type=standard secret=my_secret_key payload='{"user_id": "12345", "role": "admin"}'

# Use the generated token to test an API
/jwt_test_api url=https://api.example.com/protected jwt_token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

### Example 3: Test Multiple APIs from Configuration
```bash
# Test multiple endpoints from a configuration file
/jwt_test_multiple config_file=configs/my_api_tests.json
```

### Example 4: Auth0 Integration
```bash
# Generate Auth0 JWT and test protected endpoint
/jwt_auth0_test url=https://api.example.com/protected client_id=abc123 client_secret=xyz789 audience=https://api.example.com domain=myapp.auth0.com
```

## Output Format

The system provides comprehensive output including:

- **Status Code**: HTTP response status code
- **Response Time**: Request/response timing in milliseconds
- **Success Indicator**: Visual success/failure indicator
- **Response Headers**: All response headers
- **Response Data**: Parsed JSON or raw text response
- **Error Details**: Detailed error information if request fails
- **Timestamp**: When the test was performed

## File Structure

```
public-apis-master/
├── jwt_api_tester.py              # Main JWT API testing module
├── scripts/
│   └── jwt_api_commands.py        # Cursor command handlers
├── .cursor/
│   ├── jwt_api_commands.json      # Cursor commands configuration
│   └── jwt_hooks.json             # Cursor hooks configuration
├── configs/                       # Configuration files directory
│   ├── sample_api_tests.json      # Sample API test configuration
│   └── sample_jwt_config.json     # Sample JWT configuration
├── jwt_requirements.txt           # Python dependencies
└── JWT_API_TESTING_README.md      # This file
```

## Keyboard Shortcuts

The system provides keyboard shortcuts for quick access:

- `Ctrl+Shift+J`: JWT API Test
- `Ctrl+Shift+T`: Generate JWT Token
- `Ctrl+Shift+M`: Test Multiple APIs
- `Ctrl+Shift+A`: Auth0 JWT Test
- `Ctrl+Shift+F`: Firebase JWT Test
- `Ctrl+Shift+Q`: Quick API Test

## Security Considerations

1. **Secret Keys**: Never commit secret keys to version control
2. **Token Storage**: Generated tokens are saved locally - ensure proper file permissions
3. **Network Security**: Use HTTPS for all API communications
4. **Token Expiration**: Generated tokens have a 1-hour expiration by default

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed with `pip install -r jwt_requirements.txt`
2. **Permission Errors**: Check file permissions for the `configs/` directory
3. **Network Errors**: Verify internet connectivity and API endpoint availability
4. **JWT Errors**: Ensure proper JWT configuration and valid credentials

### Debug Mode

Enable debug mode by setting the environment variable:
```bash
export JWT_API_DEBUG=1
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the configuration examples
3. Open an issue on the repository

---

**Happy API Testing! 🚀** 