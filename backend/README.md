# Chatbot Portfolio - Backend

LangChain/LangGraph/MCP統合チャットボットのバックエンド

## アーキテクチャ

- AWS Lambda (Python 3.12)
- API Gateway WebSocket
- DynamoDB
- AWS Bedrock (Claude 3.5 Sonnet)
- MCP Servers (Weather, Calculator, Search)

## セットアップ

```bash
# 依存関係インストール
pip install -r requirements.txt

# ローカルビルド
sam build

# ローカルテスト
sam local invoke ConnectFunction -e events/connect-event.json
sam local invoke MessageFunction -e events/message-event.json

# デプロイ
sam deploy --guided
```

## 実装状況

- [x] プロジェクト構造
- [ ] WebSocket接続管理
- [ ] LangGraphエージェント
- [ ] MCPサーバー統合
- [ ] ストリーミング機能
- [ ] 会話履歴管理

## Next Steps

1. `src/agents/graph.py` にLangGraphエージェントを実装
2. `src/handlers/message/app.py` にメッセージ処理ロジックを実装
3. MCPサーバーを完成させる
