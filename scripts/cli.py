#!/usr/bin/env python3
"""
API Management CLI

Command-line interface for managing APIs through Claude prompts and Cursor IDE integration.
"""

import argparse
import json
import sys
import os
from pathlib import Path

# Import using relative imports since we're in the scripts directory
from hooks.api_manager import APIManager
from hooks.cursor_hooks import CursorHooks


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="API Management CLI for public-apis repository",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Add a weather API
  python cli.py add --name "OpenWeatherMap" --description "Weather data and forecasts" --auth apiKey --https Yes --cors Yes --url "https://openweathermap.org/api"

  # Validate API data
  python cli.py validate --file api_data.json

  # Suggest APIs for a category
  python cli.py suggest --category weather

  # List existing APIs
  python cli.py list --category crypto

  # Generate Cursor integration
  python cli.py cursor --generate-config

  # Process Claude prompt
  python cli.py claude --prompt "Add a new weather API called WeatherAPI"
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add API command
    add_parser = subparsers.add_parser('add', help='Add a new API')
    add_parser.add_argument('--name', required=True, help='API name')
    add_parser.add_argument('--description', required=True, help='API description')
    add_parser.add_argument('--auth', required=True, choices=['No', 'apiKey', 'OAuth', 'X-Mashape-Key', 'User-Agent'], help='Authentication type')
    add_parser.add_argument('--https', required=True, choices=['Yes', 'No'], help='HTTPS support')
    add_parser.add_argument('--cors', required=True, choices=['Yes', 'No', 'Unknown'], help='CORS support')
    add_parser.add_argument('--url', required=True, help='API URL')
    add_parser.add_argument('--postman', help='Postman collection URL')
    add_parser.add_argument('--category', help='API category (auto-detected if not provided)')
    
    # Validate API command
    validate_parser = subparsers.add_parser('validate', help='Validate API data')
    validate_parser.add_argument('--file', help='JSON file with API data')
    validate_parser.add_argument('--name', help='API name')
    validate_parser.add_argument('--description', help='API description')
    validate_parser.add_argument('--auth', help='Authentication type')
    validate_parser.add_argument('--https', help='HTTPS support')
    validate_parser.add_argument('--cors', help='CORS support')
    validate_parser.add_argument('--url', help='API URL')
    validate_parser.add_argument('--category', help='API category')
    
    # Suggest APIs command
    suggest_parser = subparsers.add_parser('suggest', help='Get API suggestions')
    suggest_parser.add_argument('--category', required=True, choices=['weather', 'crypto', 'social', 'finance'], help='API category')
    
    # List APIs command
    list_parser = subparsers.add_parser('list', help='List existing APIs')
    list_parser.add_argument('--category', required=True, choices=['weather', 'crypto', 'social', 'finance'], help='API category')
    
    # Cursor integration command
    cursor_parser = subparsers.add_parser('cursor', help='Cursor IDE integration')
    cursor_parser.add_argument('--generate-config', action='store_true', help='Generate Cursor configuration')
    cursor_parser.add_argument('--setup', action='store_true', help='Setup Cursor integration')
    
    # Claude prompt command
    claude_parser = subparsers.add_parser('claude', help='Process Claude prompt')
    claude_parser.add_argument('--prompt', required=True, help='Claude prompt/request')
    claude_parser.add_argument('--context', help='Additional context (JSON)')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize API manager
    api_manager = APIManager()
    
    try:
        if args.command == 'add':
            handle_add_command(api_manager, args)
        elif args.command == 'validate':
            handle_validate_command(api_manager, args)
        elif args.command == 'suggest':
            handle_suggest_command(api_manager, args)
        elif args.command == 'list':
            handle_list_command(api_manager, args)
        elif args.command == 'cursor':
            handle_cursor_command(api_manager, args)
        elif args.command == 'claude':
            handle_claude_command(api_manager, args)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)


def handle_add_command(api_manager, args):
    """Handle add API command."""
    api_data = {
        'name': args.name,
        'description': args.description,
        'auth': args.auth,
        'https': args.https,
        'cors': args.cors,
        'url': args.url,
        'postman_collection': args.postman or ''
    }
    
    success, message, errors = api_manager.add_api(api_data, args.category)
    
    if success:
        print(f"✅ {message}")
    else:
        print(f"❌ {message}")
        if errors:
            print("Errors:")
            for error in errors:
                print(f"  - {error}")


def handle_validate_command(api_manager, args):
    """Handle validate API command."""
    if args.file:
        with open(args.file, 'r') as f:
            api_data = json.load(f)
    else:
        api_data = {
            'name': args.name,
            'description': args.description,
            'auth': args.auth,
            'https': args.https,
            'cors': args.cors,
            'url': args.url
        }
    
    is_valid, errors = api_manager.validate_api(api_data, args.category)
    
    if is_valid:
        print("✅ API validation passed!")
        # Format and show the entry
        agent = api_manager.agents.get(api_manager._detect_category(api_data))
        if agent:
            formatted_entry = agent.format_api_entry(api_data)
            print(f"Formatted entry:\n{formatted_entry}")
    else:
        print("❌ API validation failed:")
        for error in errors:
            print(f"  - {error}")


def handle_suggest_command(api_manager, args):
    """Handle suggest APIs command."""
    suggestions = api_manager.suggest_apis(args.category)
    
    if suggestions:
        print(f"📋 Suggested {args.category} APIs:")
        for i, suggestion in enumerate(suggestions, 1):
            print(f"{i}. {suggestion['name']} - {suggestion['description']}")
            print(f"   URL: {suggestion['url']}")
            print(f"   Auth: {suggestion['auth']}")
            print()
    else:
        print(f"📭 No suggestions available for {args.category}")


def handle_list_command(api_manager, args):
    """Handle list APIs command."""
    apis = api_manager.list_apis(args.category)
    
    if apis:
        print(f"📋 Existing {args.category} APIs:")
        for api in apis:
            print(f"  - {api}")
    else:
        print(f"📭 No {args.category} APIs found in README")


def handle_cursor_command(api_manager, args):
    """Handle Cursor integration command."""
    if args.generate_config:
        config = api_manager.generate_cursor_integration()
        print("🎯 Cursor Integration Configuration:")
        print(json.dumps(config, indent=2))
        
        # Save config to file
        config_file = Path(".cursor") / "api_integration.json"
        config_file.parent.mkdir(exist_ok=True)
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
        print(f"💾 Configuration saved to {config_file}")
        
    elif args.setup:
        print("🔧 Setting up Cursor integration...")
        
        # Create .cursor directory
        cursor_dir = Path(".cursor")
        cursor_dir.mkdir(exist_ok=True)
        
        # Generate and save configs
        config = api_manager.generate_cursor_integration()
        
        # Save API manager config
        with open(cursor_dir / "api_manager.json", 'w') as f:
            json.dump(config['api_manager_config'], f, indent=2)
        
        # Save Cursor hooks config
        with open(cursor_dir / "api_hooks.json", 'w') as f:
            json.dump(api_manager.cursor_hooks.config, f, indent=2)
        
        print("✅ Cursor integration setup complete!")
        print("📋 Available commands:")
        for cmd in config['available_commands']:
            print(f"  - {cmd}")
        print("\n🎯 Setup instructions:")
        for instruction in config['setup_instructions']:
            print(f"  {instruction}")


def handle_claude_command(api_manager, args):
    """Handle Claude prompt command."""
    context = None
    if args.context:
        try:
            context = json.loads(args.context)
        except json.JSONDecodeError:
            print("❌ Invalid JSON context")
            return
    
    response = api_manager.process_claude_request(args.prompt, context)
    
    print("🤖 Claude Response:")
    print(f"Action: {response.get('action', 'unknown')}")
    print(f"Message: {response.get('message', 'No message')}")
    
    if 'data' in response and response['data']:
        print(f"Data: {json.dumps(response['data'], indent=2)}")
    
    if 'suggestions' in response and response['suggestions']:
        print("\n📋 Suggestions:")
        for suggestion in response['suggestions']:
            print(f"  - {suggestion['name']}: {suggestion['description']}")
    
    if 'cursor_context' in response:
        print(f"\n🎯 Agent: {response['cursor_context']['agent_type']}")


if __name__ == '__main__':
    main() 