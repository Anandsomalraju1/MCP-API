# API Management System

A comprehensive system for managing APIs in the public-apis repository through Claude prompts and Cursor IDE integration.

## 🎯 Overview

This system provides specialized sub-agents and hooks for managing different categories of APIs through natural language prompts. It integrates seamlessly with Cursor IDE and provides both CLI and programmatic interfaces.

## 🏗️ Architecture

```
scripts/
├── agents/           # Specialized sub-agents
│   ├── base_agent.py
│   ├── weather_agent.py
│   ├── crypto_agent.py
│   ├── social_agent.py
│   └── finance_agent.py
├── hooks/            # Cursor IDE integration
│   ├── cursor_hooks.py
│   └── api_manager.py
├── prompts/          # Claude prompt templates
│   ├── weather_prompts.py
│   ├── crypto_prompts.py
│   ├── social_prompts.py
│   ├── finance_prompts.py
│   └── general_prompts.py
├── cli.py            # Command-line interface
└── README.md         # This file
```

## 🤖 Sub-Agents

### WeatherAgent
Specialized agent for weather APIs with domain-specific validation:
- Validates weather-related terminology in descriptions
- Checks for weather-specific URL patterns
- Suggests popular weather APIs
- Ensures proper categorization

### CryptoAgent
Specialized agent for cryptocurrency APIs:
- Validates crypto-related terminology
- Checks for blockchain/DeFi patterns
- Suggests popular crypto APIs
- Ensures proper categorization

### SocialAgent
Specialized agent for social media APIs:
- Validates social media terminology
- Checks for platform-specific patterns
- Suggests popular social APIs
- Ensures proper categorization

### FinanceAgent
Specialized agent for financial APIs:
- Validates financial terminology
- Checks for banking/payment patterns
- Suggests popular finance APIs
- Ensures proper categorization

## 🔗 Cursor IDE Integration

### Features
- **Keyboard Shortcuts**: Quick access to API management functions
- **Command Palette**: Integrated commands for all operations
- **Auto-validation**: Real-time validation of API entries
- **Auto-formatting**: Automatic formatting of API entries
- **Context Awareness**: Smart category detection

### Setup
```bash
# Generate Cursor configuration
python scripts/cli.py cursor --generate-config

# Setup complete integration
python scripts/cli.py cursor --setup
```

### Keyboard Shortcuts
- `Ctrl+Shift+A`: Add weather API
- `Ctrl+Shift+C`: Add crypto API
- `Ctrl+Shift+S`: Add social API
- `Ctrl+Shift+F`: Add finance API
- `Ctrl+Shift+V`: Validate API
- `Ctrl+Shift+G`: Suggest APIs
- `Ctrl+Shift+L`: List APIs

## 📝 Claude Prompt Integration

### Using Claude Prompts
You can interact with the system through natural language prompts:

```
"Add a new weather API called WeatherAPI with current weather data"
"Validate this crypto API data"
"Suggest popular social media APIs"
"List existing finance APIs"
```

### Prompt Templates
The system includes pre-defined prompt templates for common operations:

```python
from scripts.prompts import WeatherPrompts, GeneralPrompts

# Weather-specific prompt
prompt = WeatherPrompts.add_weather_api_prompt()

# General API prompt
prompt = GeneralPrompts.validate_api_prompt()
```

## 🖥️ CLI Usage

### Basic Commands

```bash
# Add a new API
python scripts/cli.py add \
  --name "OpenWeatherMap" \
  --description "Weather data and forecasts" \
  --auth apiKey \
  --https Yes \
  --cors Yes \
  --url "https://openweathermap.org/api"

# Validate API data
python scripts/cli.py validate --file api_data.json

# Suggest APIs for a category
python scripts/cli.py suggest --category weather

# List existing APIs
python scripts/cli.py list --category crypto

# Process Claude prompt
python scripts/cli.py claude --prompt "Add a new weather API"
```

### Advanced Usage

```bash
# Add API with auto-category detection
python scripts/cli.py add \
  --name "CoinGecko" \
  --description "Cryptocurrency prices and market data" \
  --auth No \
  --https Yes \
  --cors Yes \
  --url "https://www.coingecko.com/en/api"

# Validate with specific category
python scripts/cli.py validate \
  --name "WeatherAPI" \
  --description "Weather forecasts" \
  --auth apiKey \
  --https Yes \
  --cors Yes \
  --url "https://weatherapi.com" \
  --category weather
```

## 🔧 Programmatic Usage

### Basic API Management

```python
from scripts.hooks.api_manager import APIManager

# Initialize API manager
api_manager = APIManager()

# Add a new API
api_data = {
    "name": "OpenWeatherMap",
    "description": "Weather data and forecasts",
    "auth": "apiKey",
    "https": "Yes",
    "cors": "Yes",
    "url": "https://openweathermap.org/api"
}

success, message, errors = api_manager.add_api(api_data)
print(f"Success: {success}")
print(f"Message: {message}")
if errors:
    print(f"Errors: {errors}")
```

### Using Specific Agents

```python
from scripts.agents import WeatherAgent, CryptoAgent

# Weather agent
weather_agent = WeatherAgent()
is_valid, errors = weather_agent.validate_weather_api(api_data)

# Crypto agent
crypto_agent = CryptoAgent()
suggestions = crypto_agent.get_crypto_api_suggestions()
```

### Claude Integration

```python
from scripts.hooks.api_manager import APIManager

api_manager = APIManager()

# Process Claude prompt
response = api_manager.process_claude_request(
    "Add a new weather API called WeatherAPI with current weather data"
)

print(f"Action: {response['action']}")
print(f"Message: {response['message']}")
```

## 📋 API Data Format

All APIs must follow this format:

```json
{
    "name": "API Name",
    "description": "Brief description under 100 chars",
    "auth": "No|apiKey|OAuth|X-Mashape-Key|User-Agent",
    "https": "Yes|No",
    "cors": "Yes|No|Unknown",
    "url": "https://api-url.com",
    "postman_collection": "https://postman-collection-url.com"
}
```

## ✅ Validation Rules

### General Rules
- Description must be under 100 characters
- API name cannot end with "API"
- API name cannot include TLD (e.g., .com)
- All required fields must be present
- Auth, HTTPS, and CORS must have valid values

### Category-Specific Rules
- **Weather**: Description must mention weather-related terms
- **Crypto**: Description must mention cryptocurrency-related terms
- **Social**: Description must mention social media-related terms
- **Finance**: Description must mention financial-related terms

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r scripts/requirements.txt
   ```

2. **Setup Cursor Integration**
   ```bash
   python scripts/cli.py cursor --setup
   ```

3. **Add Your First API**
   ```bash
   python scripts/cli.py add \
     --name "Open-Meteo" \
     --description "Free weather API with hourly forecasts" \
     --auth No \
     --https Yes \
     --cors Yes \
     --url "https://open-meteo.com/"
   ```

4. **Use Claude Prompts**
   ```bash
   python scripts/cli.py claude --prompt "Suggest popular weather APIs"
   ```

## 🔍 Examples

### Adding a Weather API
```bash
python scripts/cli.py add \
  --name "WeatherAPI" \
  --description "Real-time weather data and forecasts" \
  --auth apiKey \
  --https Yes \
  --cors Yes \
  --url "https://www.weatherapi.com/" \
  --postman "https://www.postman.com/collection/..."
```

### Validating API Data
```bash
python scripts/cli.py validate \
  --name "CoinGecko" \
  --description "Cryptocurrency prices and market data" \
  --auth No \
  --https Yes \
  --cors Yes \
  --url "https://www.coingecko.com/en/api" \
  --category crypto
```

### Using Claude Prompts
```bash
# Add API through natural language
python scripts/cli.py claude --prompt "Add a new cryptocurrency API called CoinGecko that provides free crypto prices"

# Validate through natural language
python scripts/cli.py claude --prompt "Validate this weather API data: OpenWeatherMap with weather forecasts"

# Get suggestions through natural language
python scripts/cli.py claude --prompt "Suggest popular social media APIs for the repository"
```

## 🛠️ Development

### Adding New Agents
1. Create a new agent class inheriting from `BaseAgent`
2. Implement category-specific validation methods
3. Add suggestion methods for popular APIs
4. Update the agent registry in `APIManager`

### Adding New Prompt Templates
1. Create prompt template methods in the appropriate prompt class
2. Follow the existing pattern for consistency
3. Update the prompt registry if needed

### Extending Cursor Integration
1. Add new commands to `CursorHooks`
2. Update keyboard shortcuts in the configuration
3. Test the integration thoroughly

## 📚 API Reference

### APIManager
- `add_api(api_data, category=None)`: Add new API
- `validate_api(api_data, category=None)`: Validate API data
- `suggest_apis(category)`: Get API suggestions
- `list_apis(category)`: List existing APIs
- `process_claude_request(prompt, context=None)`: Process Claude prompt

### BaseAgent
- `validate_api_entry(api_data)`: Validate API entry
- `format_api_entry(api_data)`: Format API entry
- `insert_api_in_order(content, category, new_entry)`: Insert API in order

### CursorHooks
- `process_claude_prompt(prompt, context=None)`: Process Claude prompt
- `create_cursor_commands()`: Create Cursor commands
- `generate_cursor_config()`: Generate Cursor configuration

## 🤝 Contributing

1. Follow the existing code structure
2. Add tests for new functionality
3. Update documentation for new features
4. Ensure all validation rules are followed
5. Test with both CLI and programmatic interfaces

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](../LICENSE) file for details. 