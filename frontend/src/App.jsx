import { useState, useEffect } from 'react';
import './App.css';
import Header from './components/Header';
import ChatPanel from './components/ChatPanel';
import InsightsPanel from './components/InsightsPanel';
import QueryHistory from './components/QueryHistory';
import FilterBar from './components/FilterBar';
import { useChat } from './hooks/useChat';
import { fetchGenres, fetchRegions } from './utils/api';

function App() {
  const chat = useChat();
  const [showHistory, setShowHistory] = useState(true);
  const [showInsights, setShowInsights] = useState(true);
  const [genres, setGenres] = useState([]);
  const [regions, setRegions] = useState([]);
  const [filters, setFilters] = useState({});

  useEffect(() => {
    fetchGenres().then((d) => setGenres(d.genres || [])).catch(() => {});
    fetchRegions().then((d) => setRegions(d.regions || [])).catch(() => {});
  }, []);

  const handleSend = (text) => {
    chat.send(text, Object.keys(filters).length > 0 ? filters : null);
  };

  const handleHistoryClick = (query) => {
    handleSend(query);
  };

  return (
    <div className="app">
      <Header
        showHistory={showHistory}
        setShowHistory={setShowHistory}
        showInsights={showInsights}
        setShowInsights={setShowInsights}
        onClearChat={chat.clearChat}
      />
      <FilterBar
        genres={genres}
        regions={regions}
        filters={filters}
        setFilters={setFilters}
      />
      <div className="app-body">
        {showHistory && (
          <QueryHistory
            history={chat.queryHistory}
            onSelect={handleHistoryClick}
          />
        )}
        <div className="main-content">
          <ChatPanel
            messages={chat.messages}
            isLoading={chat.isLoading}
            onSend={handleSend}
          />
          {showInsights && (
            <InsightsPanel chartData={chat.chartData} />
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
