'use client';

import { useEffect, useRef } from 'react';

interface Message {
  type: 'stream' | 'done' | 'error' | 'user';
  content?: string;
  metadata?: any;
}

interface Props {
  messages: Message[];
}

export default function MessageList({ messages }: Props) {
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight;
    }
  }, [messages]);

  return (
    <div ref={scrollRef} className="flex-1 overflow-y-auto p-4 space-y-4">
      {messages.length === 0 && (
        <div className="text-center text-gray-500 mt-10">
          <p>メッセージを入力してチャットを開始してください</p>
        </div>
      )}

      {messages.map((msg, idx) => (
        <div key={idx} className={`flex ${msg.type === 'user' ? 'justify-end' : 'justify-start'}`}>
          <div className={`max-w-[70%] rounded-lg p-3 ${
            msg.type === 'user'
              ? 'bg-blue-500 text-white'
              : msg.type === 'error'
              ? 'bg-red-100 text-red-800'
              : 'bg-gray-100 text-gray-800'
          }`}>
            <p className="whitespace-pre-wrap">{msg.content}</p>
            {msg.metadata?.tools_called && (
              <div className="mt-2 text-xs opacity-75">
                🛠️ {msg.metadata.tools_called.join(', ')}
              </div>
            )}
          </div>
        </div>
      ))}
    </div>
  );
}
