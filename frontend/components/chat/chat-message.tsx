import React from 'react';
import { Message } from '@/types/chat';
import { cn } from '@/lib/utils';
import { User, Bot, AlertCircle } from 'lucide-react';

interface ChatMessageProps {
  message: Message;
}

export function ChatMessage({ message }: ChatMessageProps) {
  const isUser = message.role === 'user';
  const isSystem = message.role === 'system';
  const isTool = message.role === 'tool';

  if (isTool) return null; // Don't display tool outputs directly for now

  return (
    <div
      className={cn(
        "flex w-full items-start gap-2 p-4",
        isUser ? "flex-row-reverse" : "flex-row",
        isSystem ? "justify-center" : ""
      )}
    >
      <div
        className={cn(
          "flex h-8 w-8 shrink-0 select-none items-center justify-center rounded-full border",
          isUser ? "bg-primary text-primary-foreground" : "bg-muted text-muted-foreground",
          isSystem ? "bg-destructive/10 text-destructive" : ""
        )}
      >
        {isUser ? <User className="h-4 w-4" /> : isSystem ? <AlertCircle className="h-4 w-4" /> : <Bot className="h-4 w-4" />}
      </div>
      <div
        className={cn(
          "flex-1 space-y-2 overflow-hidden px-1",
          isUser ? "text-right" : "text-left",
          isSystem ? "text-center text-sm text-destructive" : ""
        )}
      >
        <div className="prose break-words text-sm leading-7 dark:prose-invert">
          {message.content}
        </div>
      </div>
    </div>
  );
}
