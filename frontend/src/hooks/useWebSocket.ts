'use client';

import { useEffect, useState, useCallback } from 'react';

interface Message {
  type: 'stream' | 'done' | 'error' | 'user';
  content?: string;
  metadata?: any;
}

export function useWebSocket(sessionId: string) {
  const [ws, setWs] = useState<WebSocket | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [isConnected, setIsConnected] = useState(false);

  useEffect(() => {
    const wsUrl = process.env.NEXT_PUBLIC_WS_URL;

    if (!wsUrl) {
      console.error('WebSocket URL not configured');
      return;
    }

    const websocket = new WebSocket(wsUrl);

    websocket.onopen = () => {
      setIsConnected(true);
      console.log('WebSocket connected');
    };

    websocket.onmessage = (event) => {
      const message: Message = JSON.parse(event.data);
      setMessages(prev => [...prev, message]);
    };

    websocket.onerror = (error) => {
      console.error('WebSocket error:', error);
    };

    websocket.onclose = () => {
      setIsConnected(false);
      console.log('WebSocket disconnected');
    };

    setWs(websocket);

    return () => {
      websocket.close();
    };
  }, []);

  const sendMessage = useCallback((message: string) => {
    if (ws && isConnected) {
      // ユーザーメッセージを即座に表示
      setMessages(prev => [...prev, {
        type: 'user',
        content: message
      }]);

      // サーバーに送信
      ws.send(JSON.stringify({
        action: 'sendMessage',
        session_id: sessionId,
        user_id: 'demo-user',
        message
      }));
    }
  }, [ws, isConnected, sessionId]);

  return { sendMessage, messages, isConnected };
}
