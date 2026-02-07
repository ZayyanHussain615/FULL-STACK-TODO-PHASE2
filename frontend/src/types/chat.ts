/**
 * TypeScript types for the Todo AI Chatbot Integration
 */

export interface Conversation {
  id: string;
  title: string;
  created_at: string;
  updated_at: string;
  is_active: boolean;
}

export interface Message {
  id: string;
  conversation_id: string;
  sender_type: 'user' | 'ai';
  content: string;
  timestamp: string;
  role: string;
  metadata?: Record<string, any>;
}

export interface ChatRequest {
  message: string;
  conversation_id?: string;
}

export interface ChatResponse {
  conversation_id: string;
  message: string;
  timestamp: string;
  action_taken?: {
    type: string;
    status: string;
    result_message?: string;
  };
}

export interface ChatState {
  currentConversationId: string | null;
  messages: Message[];
  isLoading: boolean;
  error: string | null;
  conversations: Conversation[];
}

export interface TaskAction {
  type: 'create_task' | 'update_task' | 'delete_task' | 'query_tasks' | 'none';
  taskId?: string;
  status: 'pending' | 'completed' | 'failed';
  resultMessage?: string;
}