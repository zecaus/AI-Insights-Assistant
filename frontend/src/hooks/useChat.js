import { useState, useCallback, useRef } from 'react';
import { sendMessage } from '../utils/api';

export function useChat() {
  const [messages, setMessages] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [conversationId, setConversationId] = useState(null);
  const [chartData, setChartData] = useState(null);
  const [queryHistory, setQueryHistory] = useState([]);
  const [error, setError] = useState(null);

  const send = useCallback(async (text, filters = null) => {
    if (!text.trim() || isLoading) return;

    const userMsg = {
      id: Date.now(),
      role: 'user',
      content: text,
      timestamp: new Date().toISOString(),
    };

    setMessages((prev) => [...prev, userMsg]);
    setIsLoading(true);
    setError(null);

    try {
      const result = await sendMessage(text, conversationId, filters);

      const assistantMsg = {
        id: Date.now() + 1,
        role: 'assistant',
        content: result.response,
        sources: result.sources || [],
        toolTrace: result.tool_trace || [],
        chartData: result.chart_data || null,
        timestamp: new Date().toISOString(),
      };

      setMessages((prev) => [...prev, assistantMsg]);
      setConversationId(result.conversation_id);

      if (result.chart_data) {
        setChartData(result.chart_data);
      }

      // Add to query history
      setQueryHistory((prev) => [
        {
          id: Date.now(),
          query: text,
          timestamp: new Date().toISOString(),
          sources: result.sources?.map((s) => s.type) || [],
        },
        ...prev,
      ].slice(0, 20)); // Keep last 20

    } catch (err) {
      setError(err.message);
      const errorMsg = {
        id: Date.now() + 1,
        role: 'assistant',
        content: `⚠️ Error: ${err.message}. Please check that the backend is running on port 8000.`,
        sources: [],
        toolTrace: [],
        timestamp: new Date().toISOString(),
        isError: true,
      };
      setMessages((prev) => [...prev, errorMsg]);
    } finally {
      setIsLoading(false);
    }
  }, [conversationId, isLoading]);

  const clearChat = useCallback(() => {
    setMessages([]);
    setConversationId(null);
    setChartData(null);
    setError(null);
  }, []);

  return {
    messages,
    isLoading,
    conversationId,
    chartData,
    queryHistory,
    error,
    send,
    clearChat,
    setChartData,
  };
}
