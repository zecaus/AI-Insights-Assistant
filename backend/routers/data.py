"""Data API router — movies, genres, regions."""
from fastapi import APIRouter, HTTPException
from services.sql_service import SQLService
from services.csv_service import CSVService
from utils.logging_config import get_logger

logger = get_logger("router.data")
router = APIRouter(prefix="/api/data", tags=["Data"])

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


@router.get("/movies")
async def get_movies(genre: str = None, limit: int = 50):
    """Get list of movies with optional genre filter."""
    sql = "SELECT movie_id, title, genre, release_date, budget, revenue, rating, status FROM movies"
    if genre:
        sql += f" WHERE genre = '{genre}'"
    sql += f" ORDER BY revenue DESC LIMIT {min(limit, 100)}"
    
    result = get_sql().execute_query(sql)
    if "error" in result and result["error"]:
        raise HTTPException(status_code=400, detail=result["error"])
    return {"movies": result["rows"], "count": result["row_count"]}


@router.get("/genres")
async def get_genres():
    """Get list of available genres."""
    result = get_sql().execute_query("SELECT DISTINCT genre FROM movies ORDER BY genre")
    if "error" in result and result["error"]:
        raise HTTPException(status_code=400, detail=result["error"])
    return {"genres": [r["genre"] for r in result["rows"]]}


@router.get("/regions")
async def get_regions():
    """Get list of available regions/cities."""
    result = get_sql().execute_query("SELECT DISTINCT city FROM regional_performance ORDER BY city")
    if "error" in result and result["error"]:
        raise HTTPException(status_code=400, detail=result["error"])
    return {"regions": [r["city"] for r in result["rows"]]}


@router.get("/datasets")
async def get_datasets():
    """Get list of available datasets."""
    return {"datasets": get_csv().get_available_datasets()}
