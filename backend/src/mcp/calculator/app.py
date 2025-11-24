import json

def handler(event, context):
    """
    Calculator MCP Server
    TODO: 実装予定
    - 安全な数式評価
    - MCPプロトコル準拠
    """
    body = json.loads(event.get('body', '{}'))
    method = body.get('method')

    if method == 'tools/list':
        return {
            'statusCode': 200,
            'body': json.dumps({
                'tools': [{
                    'name': 'calculate',
                    'description': '数式を計算',
                    'inputSchema': {
                        'type': 'object',
                        'properties': {
                            'expression': {'type': 'string'}
                        },
                        'required': ['expression']
                    }
                }]
            })
        }

    # TODO: tools/call実装

    return {
        'statusCode': 400,
        'body': json.dumps({'error': 'Not implemented'})
    }
