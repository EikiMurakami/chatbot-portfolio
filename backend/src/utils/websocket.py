"""
WebSocket通信ユーティリティ
TODO: 実装予定
- メッセージ送信
- ストリーミング送信
"""

import boto3
import json
import os

apigateway = boto3.client('apigatewaymanagementapi',
    endpoint_url=os.environ.get('WEBSOCKET_API_ENDPOINT'))

async def send_message(connection_id: str, message: dict):
    """WebSocket経由でメッセージ送信 - TODO"""
    pass

async def send_stream_chunk(connection_id: str, chunk: str, metadata: dict = None):
    """ストリーミングチャンク送信 - TODO"""
    pass
