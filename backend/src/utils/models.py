"""
Pydanticモデル定義
"""

from pydantic import BaseModel, Field
from typing import Optional, List

class MessageRequest(BaseModel):
    """メッセージリクエスト"""
    action: str = Field(default="sendMessage")
    session_id: str
    user_id: str
    message: str

class IntentClassification(BaseModel):
    """意図分類結果"""
    intent: str = Field(description="qa, tool_use, or chitchat")
    confidence: float
    reasoning: str

class StreamResponse(BaseModel):
    """ストリーミングレスポンス"""
    type: str = "stream"
    session_id: str
    content: str
    metadata: Optional[dict] = None

class DoneResponse(BaseModel):
    """完了レスポンス"""
    type: str = "done"
    session_id: str
    full_response: str
    metadata: Optional[dict] = None
