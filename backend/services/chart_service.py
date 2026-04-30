"""Chart Data Service — Generates Recharts-compatible chart data."""
from typing import Any
from utils.logging_config import get_logger

logger = get_logger("chart_service")

# Color palette for charts
CHART_COLORS = [
    "#6366f1", "#8b5cf6", "#a855f7", "#d946ef", "#ec4899",
    "#f43f5e", "#f97316", "#eab308", "#22c55e", "#06b6d4",
    "#3b82f6", "#6d28d9"
]


class ChartService:
    """Service for generating chart-ready data for frontend visualization."""
    
    def generate_chart(self, chart_type: str, title: str, data: list[dict],
                       x_key: str = "name", y_keys: list[str] = None) -> dict[str, Any]:
        """
        Generate Recharts-compatible chart data.
        
        Args:
            chart_type: 'bar', 'line', or 'pie'
            title: Chart title
            data: List of data points
            x_key: Key for x-axis labels
            y_keys: Keys for y-axis values
        """
        if not y_keys:
            y_keys = ["value"]
        
        if chart_type not in ("bar", "line", "pie"):
            chart_type = "bar"
        
        # Assign colors
        colors = CHART_COLORS[:len(y_keys)]
        
        # For pie charts, add color to each data point
        if chart_type == "pie":
            for i, item in enumerate(data):
                item["fill"] = CHART_COLORS[i % len(CHART_COLORS)]
        
        chart_data = {
            "chart_type": chart_type,
            "title": title,
            "data": data,
            "x_key": x_key,
            "y_keys": y_keys,
            "colors": colors
        }
        
        logger.info(f"Generated {chart_type} chart: '{title}' with {len(data)} data points")
        return chart_data
