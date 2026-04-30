import './QueryHistory.css';
import SourceBadge from './SourceBadge';

export default function QueryHistory({ history, onSelect }) {
  return (
    <div className="query-history animate-slide-right">
      <div className="history-header">
        <h3 className="history-title">Recent Queries</h3>
      </div>
      
      <div className="history-list">
        {history.length === 0 ? (
          <div className="history-empty">
            <p>Your query history will appear here.</p>
          </div>
        ) : (
          history.map((item) => (
            <div key={item.id} className="history-item" onClick={() => onSelect(item.query)}>
              <div className="history-item-top">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="history-icon">
                  <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>
                </svg>
                <span className="history-query">{item.query}</span>
              </div>
              
              <div className="history-item-bottom">
                <span className="history-time">
                  {new Date(item.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                </span>
                <div className="history-sources-mini">
                  {[...new Set(item.sources)].map((source, i) => (
                    <span key={i} className={`source-dot source-${source}`} title={source}></span>
                  ))}
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  );
}
