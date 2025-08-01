# JWT API Testing Slash Commands for Cursor IDE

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
