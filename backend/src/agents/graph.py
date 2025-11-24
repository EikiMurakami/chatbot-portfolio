"""
LangGraph Agent定義
TODO: 実装予定
- StateGraph定義
- ノード追加
- エッジ設定
"""

from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage
from operator import add

class AgentState(TypedDict):
    """エージェント状態"""
    messages: Annotated[Sequence[BaseMessage], add]
    user_intent: str
    tool_calls: list
    current_node: str
    session_id: str
    user_id: str
    metadata: dict

def create_agent_graph():
    """
    LangGraphエージェントを作成
    TODO: 実装
    """
    pass
