import json
import os
import boto3

dynamodb = boto3.resource('dynamodb')
sessions_table = dynamodb.Table(os.environ['SESSIONS_TABLE'])

def handler(event, context):
    """
    WebSocket切断時のハンドラー
    TODO: 実装予定
    - セッション情報のクリーンアップ
    """
    connection_id = event['requestContext']['connectionId']

    print(f"Disconnected: {connection_id}")

    # TODO: セッション情報を削除

    return {
        'statusCode': 200,
        'body': 'Disconnected'
    }
