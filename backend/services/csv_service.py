"""CSV Analytics Service — Direct pandas analysis on CSV business data."""
import os
import pandas as pd
from typing import Any
from utils.logging_config import get_logger
from config import get_settings

logger = get_logger("csv_service")


class CSVService:
    """Service for performing analytics on CSV business data files."""
    
    def __init__(self):
        self.settings = get_settings()
        self.csv_dir = self.settings.CSV_DIR
        self._dataframes: dict[str, pd.DataFrame] = {}
        self._load_csvs()
    
    def _load_csvs(self):
        """Load all CSV files into memory."""
        csv_files = [
            "movies.csv", "viewers.csv", "watch_activity.csv",
            "reviews.csv", "marketing_spend.csv", "regional_performance.csv"
        ]
        for fname in csv_files:
            path = os.path.join(self.csv_dir, fname)
            if os.path.exists(path):
                key = fname.replace(".csv", "")
                self._dataframes[key] = pd.read_csv(path)
                logger.info(f"Loaded {fname}: {len(self._dataframes[key])} rows")
            else:
                logger.warning(f"CSV file not found: {path}")
    
    def analyze(self, analysis_type: str, filters: dict = None) -> dict[str, Any]:
        """
        Perform analytics on CSV data.
        
        Args:
            analysis_type: Type of analysis (e.g., 'genre_performance', 'top_movies', 
                          'viewer_demographics', 'marketing_roi', 'engagement_trends')
            filters: Optional filters (genre, date_range, city, etc.)
        
        Returns:
            dict with analysis results
        """
        filters = filters or {}
        
        try:
            if analysis_type == "genre_performance":
                return self._genre_performance(filters)
            elif analysis_type == "top_movies":
                return self._top_movies(filters)
            elif analysis_type == "viewer_demographics":
                return self._viewer_demographics(filters)
            elif analysis_type == "marketing_roi":
                return self._marketing_roi(filters)
            elif analysis_type == "engagement_trends":
                return self._engagement_trends(filters)
            elif analysis_type == "movie_comparison":
                return self._movie_comparison(filters)
            elif analysis_type == "regional_analysis":
                return self._regional_analysis(filters)
            elif analysis_type == "comedy_analysis":
                return self._comedy_analysis(filters)
            else:
                return {"error": f"Unknown analysis type: {analysis_type}", "available_types": [
                    "genre_performance", "top_movies", "viewer_demographics",
                    "marketing_roi", "engagement_trends", "movie_comparison",
                    "regional_analysis", "comedy_analysis"
                ]}
        except Exception as e:
            logger.error(f"CSV analysis error: {e}")
            return {"error": str(e)}
    
    def _genre_performance(self, filters: dict) -> dict:
        movies = self._dataframes.get("movies", pd.DataFrame())
        if movies.empty:
            return {"error": "Movies data not available"}
        
        genre_stats = movies.groupby("genre").agg(
            count=("movie_id", "count"),
            avg_rating=("rating", "mean"),
            avg_revenue=("revenue", "mean"),
            total_revenue=("revenue", "sum"),
            avg_budget=("budget", "mean")
        ).round(2).reset_index()
        
        genre_stats["roi"] = ((genre_stats["total_revenue"] - genre_stats["avg_budget"] * genre_stats["count"]) / 
                              (genre_stats["avg_budget"] * genre_stats["count"]) * 100).round(1)
        
        return {
            "analysis": "Genre Performance Summary",
            "data": genre_stats.to_dict(orient="records"),
            "insight": f"Top genre by revenue: {genre_stats.loc[genre_stats['total_revenue'].idxmax(), 'genre']}"
        }
    
    def _top_movies(self, filters: dict) -> dict:
        movies = self._dataframes.get("movies", pd.DataFrame())
        if movies.empty:
            return {"error": "Movies data not available"}
        
        df = movies.copy()
        if "genre" in filters:
            df = df[df["genre"] == filters["genre"]]
        
        df["profit"] = df["revenue"] - df["budget"]
        df["roi_pct"] = ((df["revenue"] - df["budget"]) / df["budget"] * 100).round(1)
        top = df.nlargest(10, "revenue")[["title", "genre", "revenue", "budget", "profit", "roi_pct", "rating"]]
        
        return {
            "analysis": "Top Performing Movies",
            "data": top.to_dict(orient="records"),
            "filters_applied": filters
        }
    
    def _viewer_demographics(self, filters: dict) -> dict:
        viewers = self._dataframes.get("viewers", pd.DataFrame())
        if viewers.empty:
            return {"error": "Viewers data not available"}
        
        age_groups = pd.cut(viewers["age"], bins=[18, 25, 30, 35, 45], labels=["18-25", "26-30", "31-35", "36-45"])
        demo = viewers.copy()
        demo["age_group"] = age_groups
        
        by_tier = demo.groupby("subscription_tier").size().reset_index(name="count")
        by_gender = demo.groupby("gender").size().reset_index(name="count")
        by_age = demo.groupby("age_group").size().reset_index(name="count")
        
        return {
            "analysis": "Viewer Demographics",
            "by_tier": by_tier.to_dict(orient="records"),
            "by_gender": by_gender.to_dict(orient="records"),
            "by_age": by_age.to_dict(orient="records"),
            "total_viewers": len(viewers)
        }
    
    def _marketing_roi(self, filters: dict) -> dict:
        marketing = self._dataframes.get("marketing_spend", pd.DataFrame())
        movies = self._dataframes.get("movies", pd.DataFrame())
        if marketing.empty:
            return {"error": "Marketing data not available"}
        
        by_channel = marketing.groupby("channel").agg(
            total_spend=("spend", "sum"),
            total_impressions=("impressions", "sum"),
            total_clicks=("clicks", "sum"),
            total_conversions=("conversions", "sum")
        ).reset_index()
        
        by_channel["cpc"] = (by_channel["total_spend"] / by_channel["total_clicks"].replace(0, 1)).round(2)
        by_channel["conversion_rate"] = (by_channel["total_conversions"] / by_channel["total_impressions"] * 100).round(2)
        
        return {
            "analysis": "Marketing ROI by Channel",
            "data": by_channel.to_dict(orient="records")
        }
    
    def _engagement_trends(self, filters: dict) -> dict:
        activity = self._dataframes.get("watch_activity", pd.DataFrame())
        if activity.empty:
            return {"error": "Watch activity data not available"}
        
        activity_copy = activity.copy()
        activity_copy["month"] = pd.to_datetime(activity_copy["watch_date"]).dt.to_period("M").astype(str)
        
        monthly = activity_copy.groupby("month").agg(
            total_watches=("activity_id", "count"),
            avg_duration=("watch_duration_min", "mean"),
            completion_rate=("completed", "mean")
        ).round(2).reset_index()
        
        monthly["completion_rate"] = (monthly["completion_rate"] * 100).round(1)
        
        return {
            "analysis": "Monthly Engagement Trends",
            "data": monthly.to_dict(orient="records")
        }
    
    def _movie_comparison(self, filters: dict) -> dict:
        movies = self._dataframes.get("movies", pd.DataFrame())
        reviews = self._dataframes.get("reviews", pd.DataFrame())
        activity = self._dataframes.get("watch_activity", pd.DataFrame())
        marketing = self._dataframes.get("marketing_spend", pd.DataFrame())
        
        titles = filters.get("titles", [])
        if not titles:
            return {"error": "Please provide movie titles to compare in filters.titles"}
        
        movie_data = movies[movies["title"].isin(titles)]
        if movie_data.empty:
            return {"error": f"No movies found matching: {titles}"}
        
        comparison = []
        for _, movie in movie_data.iterrows():
            mid = movie["movie_id"]
            movie_reviews = reviews[reviews["movie_id"] == mid]
            movie_watches = activity[activity["movie_id"] == mid]
            movie_marketing = marketing[marketing["movie_id"] == mid]
            
            comparison.append({
                "title": movie["title"],
                "genre": movie["genre"],
                "revenue": movie["revenue"],
                "budget": movie["budget"],
                "rating": movie["rating"],
                "review_count": len(movie_reviews),
                "avg_review_rating": round(movie_reviews["rating"].mean(), 1) if len(movie_reviews) > 0 else 0,
                "total_watches": len(movie_watches),
                "avg_watch_duration": round(movie_watches["watch_duration_min"].mean(), 1) if len(movie_watches) > 0 else 0,
                "marketing_spend": movie_marketing["spend"].sum() if len(movie_marketing) > 0 else 0
            })
        
        return {
            "analysis": f"Movie Comparison: {' vs '.join(titles)}",
            "data": comparison
        }
    
    def _regional_analysis(self, filters: dict) -> dict:
        regional = self._dataframes.get("regional_performance", pd.DataFrame())
        if regional.empty:
            return {"error": "Regional data not available"}
        
        month_filter = filters.get("month")
        df = regional.copy()
        if month_filter:
            df = df[df["month"] == month_filter]
        
        by_city = df.groupby("city").agg(
            total_views=("views", "sum"),
            total_revenue=("revenue", "sum"),
            titles_count=("movie_id", "nunique")
        ).round(0).reset_index().sort_values("total_views", ascending=False)
        
        return {
            "analysis": "Regional Performance",
            "data": by_city.head(15).to_dict(orient="records"),
            "filters_applied": filters
        }
    
    def _comedy_analysis(self, filters: dict) -> dict:
        movies = self._dataframes.get("movies", pd.DataFrame())
        reviews = self._dataframes.get("reviews", pd.DataFrame())
        marketing = self._dataframes.get("marketing_spend", pd.DataFrame())
        activity = self._dataframes.get("watch_activity", pd.DataFrame())
        
        comedy_movies = movies[movies["genre"] == "Comedy"]
        other_movies = movies[movies["genre"] != "Comedy"]
        
        comedy_ids = comedy_movies["movie_id"].tolist()
        comedy_reviews = reviews[reviews["movie_id"].isin(comedy_ids)]
        comedy_marketing = marketing[marketing["movie_id"].isin(comedy_ids)]
        comedy_watches = activity[activity["movie_id"].isin(comedy_ids)]
        
        return {
            "analysis": "Comedy Genre Deep Dive",
            "comedy_stats": {
                "movie_count": len(comedy_movies),
                "avg_rating": round(comedy_movies["rating"].mean(), 2),
                "avg_revenue": round(comedy_movies["revenue"].mean(), 0),
                "avg_budget": round(comedy_movies["budget"].mean(), 0),
                "avg_roi_pct": round(((comedy_movies["revenue"].mean() - comedy_movies["budget"].mean()) / comedy_movies["budget"].mean() * 100), 1),
                "avg_review_rating": round(comedy_reviews["rating"].mean(), 2) if len(comedy_reviews) > 0 else 0,
                "total_marketing_spend": comedy_marketing["spend"].sum() if len(comedy_marketing) > 0 else 0,
                "total_watches": len(comedy_watches)
            },
            "other_genres_avg": {
                "avg_rating": round(other_movies["rating"].mean(), 2),
                "avg_revenue": round(other_movies["revenue"].mean(), 0),
                "avg_roi_pct": round(((other_movies["revenue"].mean() - other_movies["budget"].mean()) / other_movies["budget"].mean() * 100), 1)
            },
            "comedy_titles": comedy_movies[["title", "rating", "revenue", "budget"]].to_dict(orient="records")
        }
    
    def get_available_datasets(self) -> list[str]:
        """Return list of loaded datasets."""
        return list(self._dataframes.keys())
