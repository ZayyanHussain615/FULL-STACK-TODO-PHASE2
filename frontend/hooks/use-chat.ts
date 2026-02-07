import { useState, useCallback, useEffect } from 'react';
import { useAuth } from '@/hooks/auth-context';
import { Message, ChatResponse } from '@/types/chat';

export const useChat = () => {
  const { token } = useAuth();
  const [messages, setMessages] = useState<Message[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState<string | null>(null);

  // Load conversation ID from local storage on mount
  useEffect(() => {
    const storedId = localStorage.getItem('chat_conversation_id');
    if (storedId) {
      setConversationId(storedId);
    }
  }, []);

  // Fetch messages when conversationId changes
  useEffect(() => {
    if (!conversationId || !token) return;

    const fetchHistory = async () => {
      setIsLoading(true);
      try {
        const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/chat/${conversationId}`, {
          headers: {
            'Authorization': `Bearer ${token}`,
          },
        });

        if (response.ok) {
          const history = await response.json();
          setMessages(history);
        } else {
            // If fetch fails (e.g. 404 or 403), clear local storage
            if (response.status === 404 || response.status === 403) {
                localStorage.removeItem('chat_conversation_id');
                setConversationId(null);
                setMessages([]);
            }
        }
      } catch (error) {
        console.error('Failed to fetch chat history:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchHistory();
  }, [conversationId, token]);

  const sendMessage = useCallback(async (content: string) => {
    if (!token) return;

    const tempId = Date.now().toString();
    const userMessage: Message = {
      id: tempId,
      role: 'user',
      content,
      createdAt: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setIsLoading(true);

    try {
      const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${token}`,
        },
        body: JSON.stringify({
          message: content,
          conversation_id: conversationId,
        }),
      });

      if (!response.ok) {
        throw new Error('Failed to send message');
      }

      const data: ChatResponse = await response.json();
      
      if (data.conversation_id && data.conversation_id !== conversationId) {
        setConversationId(data.conversation_id);
        localStorage.setItem('chat_conversation_id', data.conversation_id);
      }

      const assistantMessage: Message = {
        id: Date.now().toString() + '-ai',
        role: 'assistant',
        content: data.response,
        createdAt: new Date(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      setMessages((prev) => prev.filter(m => m.id !== tempId)); // Remove failed message or show error
      setMessages((prev) => [...prev, {
        id: Date.now().toString() + '-error',
        role: 'system',
        content: 'Error sending message. Please try again.',
        createdAt: new Date()
      }]);
    } finally {
      setIsLoading(false);
    }
  }, [token, conversationId]);

  const clearChat = useCallback(() => {
    setMessages([]);
    setConversationId(null);
    localStorage.removeItem('chat_conversation_id');
  }, []);

  return {
    messages,
    isLoading,
    sendMessage,
    clearChat,
    conversationId
  };
};