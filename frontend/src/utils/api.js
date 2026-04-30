const API_BASE = 'http://localhost:8000';
const API_KEY = 'insights-demo-key-2025';

const headers = {
  'Content-Type': 'application/json',
  'X-API-Key': API_KEY,
};

export async function sendMessage(message, conversationId = null, filters = null) {
  const response = await fetch(`${API_BASE}/api/chat`, {
    method: 'POST',
    headers,
    body: JSON.stringify({
      message,
      conversation_id: conversationId,
      filters,
    }),
  });

  if (!response.ok) {
    const err = await response.json().catch(() => ({}));
    throw new Error(err.detail || `HTTP ${response.status}`);
  }

  return response.json();
}

export async function fetchOverview() {
  const response = await fetch(`${API_BASE}/api/analytics/overview`, { headers });
  if (!response.ok) throw new Error('Failed to fetch overview');
  return response.json();
}

export async function fetchGenres() {
  const response = await fetch(`${API_BASE}/api/data/genres`, { headers });
  if (!response.ok) throw new Error('Failed to fetch genres');
  return response.json();
}

export async function fetchRegions() {
  const response = await fetch(`${API_BASE}/api/data/regions`, { headers });
  if (!response.ok) throw new Error('Failed to fetch regions');
  return response.json();
}

export async function fetchTrends() {
  const response = await fetch(`${API_BASE}/api/analytics/trends`, { headers });
  if (!response.ok) throw new Error('Failed to fetch trends');
  return response.json();
}

export async function fetchGenrePerformance() {
  const response = await fetch(`${API_BASE}/api/analytics/genre-performance`, { headers });
  if (!response.ok) throw new Error('Failed to fetch genre performance');
  return response.json();
}
