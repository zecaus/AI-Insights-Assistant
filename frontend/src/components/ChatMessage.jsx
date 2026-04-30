import { useState } from 'react';
import SourceBadge from './SourceBadge';
import './ChatMessage.css';

export default function ChatMessage({ message }) {
  const [showTrace, setShowTrace] = useState(false);
  const isUser = message.role === 'user';
  const isError = message.isError;

  const formatContent = (content) => {
    // Simple markdown-like formatting
    return content
      .split('\n')
      .map((line, i) => {
        // Bold
        line = line.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
        // Headers
        if (line.startsWith('### ')) return `<h4 key="${i}">${line.slice(4)}</h4>`;
        if (line.startsWith('## ')) return `<h3 key="${i}">${line.slice(3)}</h3>`;
        if (line.startsWith('# ')) return `<h2 key="${i}">${line.slice(2)}</h2>`;
        // List items
        if (line.startsWith('- ') || line.startsWith('• ')) return `<li>${line.slice(2)}</li>`;
        if (/^\d+\.\s/.test(line)) return `<li>${line.replace(/^\d+\.\s/, '')}</li>`;
        if (line.trim() === '') return '<br/>';
        return `<p>${line}</p>`;
      })
      .join('');
  };

  return (
    <div className={`chat-message ${isUser ? 'user' : 'assistant'} ${isError ? 'error' : ''} animate-fade-in`}>
      <div className="message-avatar">
        {isUser ? (
          <div className="avatar user-avatar">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
              <circle cx="12" cy="7" r="4"/>
            </svg>
          </div>
        ) : (
          <div className="avatar ai-avatar">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <path d="M12 2L2 7L12 12L22 7L12 2Z"/>
              <path d="M2 17L12 22L22 17"/>
              <path d="M2 12L12 17L22 12"/>
            </svg>
          </div>
        )}
      </div>
      <div className="message-body">
        <div className="message-content" dangerouslySetInnerHTML={{ __html: formatContent(message.content) }} />
        
        {/* Sources */}
        {message.sources && message.sources.length > 0 && (
          <div className="message-sources">
            <span className="sources-label">Sources:</span>
            {message.sources.map((s, i) => (
              <SourceBadge key={i} type={s.type} detail={s.detail} />
            ))}
          </div>
        )}

        {/* Tool Trace */}
        {message.toolTrace && message.toolTrace.length > 0 && (
          <div className="message-trace">
            <button className="trace-toggle" onClick={() => setShowTrace(!showTrace)}>
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"
                   style={{ transform: showTrace ? 'rotate(90deg)' : 'none', transition: '0.2s' }}>
                <polyline points="9 18 15 12 9 6"/>
              </svg>
              Tool Trace ({message.toolTrace.length} call{message.toolTrace.length > 1 ? 's' : ''})
            </button>
            {showTrace && (
              <div className="trace-details animate-fade-in">
                {message.toolTrace.map((t, i) => (
                  <div key={i} className="trace-item">
                    <span className="trace-tool">{t.tool}</span>
                    <span className="trace-input">{t.input_summary}</span>
                    <span className="trace-output">{t.output_summary}</span>
                    {t.duration_ms && <span className="trace-time">{t.duration_ms}ms</span>}
                  </div>
                ))}
              </div>
            )}
          </div>
        )}

        <span className="message-time">
          {new Date(message.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
        </span>
      </div>
    </div>
  );
}
