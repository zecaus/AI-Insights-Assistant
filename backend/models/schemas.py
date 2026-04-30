"""Pydantic schemas for request/response validation."""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# ── Chat Schemas ──────────────────────────────────────────────────────────────

class ChatRequest(BaseModel):
    """User chat message request."""
    message: str = Field(..., min_length=1, max_length=2000, description="User question")
    conversation_id: Optional[str] = Field(None, description="Conversation ID for context")
    filters: Optional[dict] = Field(None, description="Optional filters (genre, date range, region)")


class SourceInfo(BaseModel):
    """Information about a data source used in the response."""
    type: str = Field(..., description="Source type: sql, pdf, csv")
    detail: str = Field(..., description="Description of what was retrieved")


class ToolTrace(BaseModel):
    """Trace of a tool call made during orchestration."""
    tool: str = Field(..., description="Tool name")
    input_summary: str = Field(..., description="Summary of input")
    output_summary: str = Field(..., description="Summary of output")
    duration_ms: Optional[float] = Field(None, description="Execution time")


class ChartData(BaseModel):
    """Chart data for frontend rendering."""
    chart_type: str = Field(..., description="Type: bar, line, pie")
    title: str = Field(..., description="Chart title")
    data: list[dict] = Field(..., description="Chart data points")
    x_key: str = Field("name", description="X-axis key")
    y_keys: list[str] = Field(default_factory=lambda: ["value"], description="Y-axis keys")
    colors: Optional[list[str]] = None


class ChatResponse(BaseModel):
    """AI assistant response."""
    response: str = Field(..., description="AI response text")
    sources: list[SourceInfo] = Field(default_factory=list, description="Data sources used")
    chart_data: Optional[ChartData] = None
    tool_trace: list[ToolTrace] = Field(default_factory=list, description="Tool call trace")
    conversation_id: str = Field(..., description="Conversation ID")


# ── Data Schemas ──────────────────────────────────────────────────────────────

class MovieResponse(BaseModel):
    movie_id: int
    title: str
    genre: str
    release_date: str
    budget: float
    revenue: float
    rating: float
    status: str


class AnalyticsOverview(BaseModel):
    total_movies: int
    total_viewers: int
    total_watch_events: int
    total_revenue: float
    avg_rating: float
    top_genre: str
    top_movie: str


class TrendData(BaseModel):
    period: str
    values: list[dict]


# ── Auth Schemas ──────────────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    version: str
    timestamp: str
