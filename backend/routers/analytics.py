"""Analytics API router — dashboard overview and trends."""
from fastapi import APIRouter, HTTPException
from services.sql_service import SQLService
from services.csv_service import CSVService
from utils.logging_config import get_logger

logger = get_logger("router.analytics")
router = APIRouter(prefix="/api/analytics", tags=["Analytics"])

_sql_service: SQLService = None
_csv_service: CSVService = None


def get_sql():
    global _sql_service
    if _sql_service is None:
        _sql_service = SQLService()
    return _sql_service


def get_csv():
    global _csv_service
    if _csv_service is None:
        _csv_service = CSVService()
    return _csv_service


@router.get("/overview")
async def get_overview():
    """Get dashboard overview statistics."""
    sql_svc = get_sql()
    
    movies = sql_svc.execute_query("SELECT COUNT(*) as count, AVG(rating) as avg_rating, SUM(revenue) as total_revenue FROM movies")
    viewers = sql_svc.execute_query("SELECT COUNT(*) as count FROM viewers")
    watches = sql_svc.execute_query("SELECT COUNT(*) as count FROM watch_activity")
    top_movie = sql_svc.execute_query("SELECT title FROM movies ORDER BY revenue DESC LIMIT 1")
    top_genre = sql_svc.execute_query("SELECT genre, SUM(revenue) as total FROM movies GROUP BY genre ORDER BY total DESC LIMIT 1")
    
    return {
        "total_movies": movies["rows"][0]["count"] if movies["rows"] else 0,
        "total_viewers": viewers["rows"][0]["count"] if viewers["rows"] else 0,
        "total_watch_events": watches["rows"][0]["count"] if watches["rows"] else 0,
        "total_revenue": movies["rows"][0]["total_revenue"] if movies["rows"] else 0,
        "avg_rating": round(movies["rows"][0]["avg_rating"], 2) if movies["rows"] else 0,
        "top_movie": top_movie["rows"][0]["title"] if top_movie["rows"] else "N/A",
        "top_genre": top_genre["rows"][0]["genre"] if top_genre["rows"] else "N/A"
    }


@router.get("/trends")
async def get_trends():
    """Get engagement trend data for charts."""
    csv_svc = get_csv()
    result = csv_svc.analyze("engagement_trends")
    return result


@router.get("/genre-performance")
async def get_genre_performance():
    """Get genre performance data."""
    csv_svc = get_csv()
    result = csv_svc.analyze("genre_performance")
    return result
