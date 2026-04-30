import './FilterBar.css';

export default function FilterBar({ genres, regions, filters, setFilters }) {
  const handleGenreChange = (e) => {
    const value = e.target.value;
    setFilters((prev) => {
      if (value) return { ...prev, genre: value };
      const { genre, ...rest } = prev;
      return rest;
    });
  };

  const handleRegionChange = (e) => {
    const value = e.target.value;
    setFilters((prev) => {
      if (value) return { ...prev, region: value };
      const { region, ...rest } = prev;
      return rest;
    });
  };

  const clearFilters = () => setFilters({});
  const hasFilters = Object.keys(filters).length > 0;

  return (
    <div className="filter-bar">
      <div className="filter-bar-inner">
        <span className="filter-label">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
            <polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"/>
          </svg>
          Filters
        </span>
        <select className="select" value={filters.genre || ''} onChange={handleGenreChange}>
          <option value="">All Genres</option>
          {genres.map((g) => (
            <option key={g} value={g}>{g}</option>
          ))}
        </select>
        <select className="select" value={filters.region || ''} onChange={handleRegionChange}>
          <option value="">All Regions</option>
          {regions.map((r) => (
            <option key={r} value={r}>{r}</option>
          ))}
        </select>
        {hasFilters && (
          <button className="btn btn-ghost filter-clear" onClick={clearFilters}>
            <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <line x1="18" y1="6" x2="6" y2="18"/>
              <line x1="6" y1="6" x2="18" y2="18"/>
            </svg>
            Clear
          </button>
        )}
      </div>
    </div>
  );
}
