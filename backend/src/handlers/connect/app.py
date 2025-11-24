import json
import os
import boto3
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
sessions_table = dynamodb.Table(os.environ['SESSIONS_TABLE'])

def handler(event, context):
    """
    WebSocket接続時のハンドラー
    TODO: 実装予定
    - セッションIDの生成
    - DynamoDBへのセッション情報保存
    """
    connection_id = event['requestContext']['connectionId']

    print(f"New connection: {connection_id}")

    # TODO: セッション情報をDynamoDBに保存

    return {
        'statusCode': 200,
        'body': 'Connected'
    }
