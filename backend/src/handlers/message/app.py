import json
import os
import boto3

dynamodb = boto3.resource('dynamodb')

def handler(event, context):
    """
    メッセージ受信時のハンドラー
    TODO: 実装予定
    - LangGraphエージェントの呼び出し
    - ストリーミングレスポンス
    - 会話履歴の保存
    """
    connection_id = event['requestContext']['connectionId']
    body = json.loads(event.get('body', '{}'))

    print(f"Message from {connection_id}: {body}")

    # TODO: LangGraphエージェント統合
    # TODO: ストリーミング実装

    # 一時的なエコーレスポンス
    response_message = {
        'type': 'echo',
        'message': f"Received: {body.get('message', '')}"
    }

    return {
        'statusCode': 200,
        'body': json.dumps(response_message)
    }
