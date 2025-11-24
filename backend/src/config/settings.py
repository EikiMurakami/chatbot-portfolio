"""
設定管理
"""

import os

# AWS Settings
AWS_REGION = os.environ.get('AWS_REGION', 'us-east-1')
CONVERSATIONS_TABLE = os.environ.get('CONVERSATIONS_TABLE')
SESSIONS_TABLE = os.environ.get('SESSIONS_TABLE')
KNOWLEDGE_TABLE = os.environ.get('KNOWLEDGE_TABLE')

# Bedrock Settings
BEDROCK_MODEL_ID = 'anthropic.claude-3-5-sonnet-20241022-v2:0'
BEDROCK_MAX_TOKENS = 4096

# MCP Function ARNs
WEATHER_MCP_FUNCTION = os.environ.get('WEATHER_MCP_FUNCTION')
CALCULATOR_MCP_FUNCTION = os.environ.get('CALCULATOR_MCP_FUNCTION')
SEARCH_MCP_FUNCTION = os.environ.get('SEARCH_MCP_FUNCTION')

# WebSocket
WEBSOCKET_API_ENDPOINT = os.environ.get('WEBSOCKET_API_ENDPOINT')
