import json
import os

def handler(event, context):
    """
    Weather MCP Server
    TODO: 実装予定
    - OpenWeather API統合
    - MCPプロトコル準拠
    """
    body = json.loads(event.get('body', '{}'))
    method = body.get('method')

    if method == 'tools/list':
        return {
            'statusCode': 200,
            'body': json.dumps({
                'tools': [{
                    'name': 'get_weather',
                    'description': '指定された都市の現在の天気を取得',
                    'inputSchema': {
                        'type': 'object',
                        'properties': {
                            'city': {'type': 'string'}
                        },
                        'required': ['city']
                    }
                }]
            })
        }

    # TODO: tools/call実装

    return {
        'statusCode': 400,
        'body': json.dumps({'error': 'Not implemented'})
    }
