'use client';

import { useState } from 'react';
import MessageList from './MessageList';
import InputForm from './InputForm';
import { useWebSocket } from '@/hooks/useWebSocket';

export default function ChatInterface() {
  const [sessionId] = useState(() => crypto.randomUUID());
  const { sendMessage, messages, isConnected } = useWebSocket(sessionId);

  return (
    <div className="max-w-4xl mx-auto bg-white rounded-lg shadow-lg h-[600px] flex flex-col">
      {/* ヘッダー */}
      <div className="p-4 border-b">
        <div className="flex justify-between items-center">
          <h2 className="text-xl font-semibold">チャットボット</h2>
          <span className={`text-sm ${isConnected ? 'text-green-600' : 'text-red-600'}`}>
            {isConnected ? '接続中' : '切断中'}
          </span>
        </div>
      </div>

      {/* メッセージリスト */}
      <MessageList messages={messages} />

      {/* 入力フォーム */}
      <InputForm onSubmit={sendMessage} disabled={!isConnected} />
    </div>
  );
}
