import ChartDisplay from './ChartDisplay';
import './InsightsPanel.css';

export default function InsightsPanel({ chartData }) {
  return (
    <div className="insights-panel animate-slide-left">
      <div className="insights-header">
        <h3 className="insights-title">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <rect x="3" y="3" width="18" height="18" rx="2" ry="2"/>
            <line x1="3" y1="9" x2="21" y2="9"/>
            <line x1="9" y1="21" x2="9" y2="9"/>
          </svg>
          Data Insights
        </h3>
      </div>
      
      <div className="insights-body">
        {chartData ? (
          <div className="insights-chart-container">
            <h4 className="chart-title">{chartData.title}</h4>
            <div className="chart-wrapper">
              <ChartDisplay data={chartData} />
            </div>
            <p className="chart-hint">Auto-generated based on your query.</p>
          </div>
        ) : (
          <div className="insights-empty">
            <div className="empty-icon">
              <svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                <line x1="18" y1="20" x2="18" y2="10"/>
                <line x1="12" y1="20" x2="12" y2="4"/>
                <line x1="6" y1="20" x2="6" y2="14"/>
              </svg>
            </div>
            <h4>No Active Visualization</h4>
            <p>Ask a question about trends, performance, or comparisons to generate a chart here.</p>
          </div>
        )}
      </div>
    </div>
  );
}
