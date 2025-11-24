import json
import os

def handler(event, context):
    """
    Search MCP Server (DynamoDB Knowledge Base)
    TODO: 実装予定
    - DynamoDB検索
    - MCPプロトコル準拠
    """
    body = json.loads(event.get('body', '{}'))
    method = body.get('method')

    if method == 'tools/list':
        return {
            'statusCode': 200,
            'body': json.dumps({
                'tools': [{
                    'name': 'search_knowledge',
                    'description': 'ナレッジベースを検索',
                    'inputSchema': {
                        'type': 'object',
                        'properties': {
                            'query': {'type': 'string'}
                        },
                        'required': ['query']
                    }
                }]
            })
        }

    # TODO: tools/call実装

    return {
        'statusCode': 400,
        'body': json.dumps({'error': 'Not implemented'})
    }
