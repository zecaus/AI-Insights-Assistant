import './SourceBadge.css';

const SOURCE_CONFIG = {
  sql: { label: 'SQL Database', color: 'var(--source-sql)', icon: '🗄️' },
  pdf: { label: 'PDF Document', color: 'var(--source-pdf)', icon: '📄' },
  csv: { label: 'CSV Analytics', color: 'var(--source-csv)', icon: '📊' },
};

export default function SourceBadge({ type, detail }) {
  const config = SOURCE_CONFIG[type] || { label: type, color: '#888', icon: '📁' };

  return (
    <span className="source-badge" style={{ '--badge-color': config.color }} title={detail}>
      <span className="source-icon">{config.icon}</span>
      <span className="source-label">{config.label}</span>
    </span>
  );
}
