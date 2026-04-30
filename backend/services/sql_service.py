"""SQL Query Service — Executes validated read-only queries against SQLite."""
import sqlite3
from typing import Any
from utils.security import validate_sql_query
from utils.logging_config import get_logger
from config import get_settings

logger = get_logger("sql_service")


class SQLService:
    """Service for executing validated SQL queries against the entertainment database."""
    
    def __init__(self):
        settings = get_settings()
        self.db_path = settings.DATABASE_URL.replace("sqlite:///", "")
        logger.info(f"SQL Service initialized with database: {self.db_path}")
    
    def execute_query(self, sql: str) -> dict[str, Any]:
        """
        Execute a validated SQL query and return results.
        
        Returns:
            dict with 'columns', 'rows', 'row_count', and 'query'
        """
        # Validate the query
        is_valid, reason = validate_sql_query(sql)
        if not is_valid:
            logger.warning(f"Query rejected: {reason}")
            return {"error": reason, "columns": [], "rows": [], "row_count": 0, "query": sql}
        
        try:
            # Use read-only connection
            conn = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            # Execute with row limit for safety
            limited_sql = sql.strip().rstrip(";")
            if "LIMIT" not in limited_sql.upper():
                limited_sql += " LIMIT 100"
            
            cursor.execute(limited_sql)
            rows = cursor.fetchall()
            
            if rows:
                columns = list(rows[0].keys())
                data = [dict(row) for row in rows]
            else:
                columns = []
                data = []
            
            conn.close()
            
            logger.info(f"Query executed successfully: {len(data)} rows returned")
            return {
                "columns": columns,
                "rows": data,
                "row_count": len(data),
                "query": sql
            }
            
        except Exception as e:
            logger.error(f"SQL execution error: {str(e)}")
            return {"error": str(e), "columns": [], "rows": [], "row_count": 0, "query": sql}
    
    def get_schema_info(self) -> str:
        """Get database schema information for the AI to understand the data structure."""
        return """
Database Schema (entertainment.db):

Table: movies
- movie_id (INTEGER, PK), title (TEXT), genre (TEXT), release_date (TEXT), 
  budget (REAL), revenue (REAL), rating (REAL), status (TEXT)

Table: viewers  
- viewer_id (INTEGER, PK), name (TEXT), age (INTEGER), gender (TEXT),
  city (TEXT), subscription_tier (TEXT), signup_date (TEXT)

Table: watch_activity
- activity_id (INTEGER, PK), viewer_id (INTEGER), movie_id (INTEGER),
  watch_date (TEXT), watch_duration_min (INTEGER), completed (INTEGER), device (TEXT)

Table: reviews
- review_id (INTEGER, PK), viewer_id (INTEGER), movie_id (INTEGER),
  rating (INTEGER), review_text (TEXT), review_date (TEXT)

Table: marketing_spend
- campaign_id (INTEGER, PK), movie_id (INTEGER), channel (TEXT),
  spend (REAL), impressions (INTEGER), clicks (INTEGER), conversions (INTEGER), month (TEXT)

Table: regional_performance
- region_id (INTEGER, PK), city (TEXT), movie_id (INTEGER),
  views (INTEGER), revenue (REAL), month (TEXT)

Note: All date fields are TEXT in ISO format (YYYY-MM-DD or YYYY-MM).
"""
