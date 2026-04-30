"""API Key authentication middleware."""
import time
from collections import defaultdict
from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from config import get_settings
from utils.logging_config import get_logger

logger = get_logger("auth")


class AuthMiddleware(BaseHTTPMiddleware):
    """
    Middleware for API key authentication and rate limiting.
    Protects all /api/* routes except health check.
    """
    
    def __init__(self, app):
        super().__init__(app)
        self.settings = get_settings()
        self.request_counts: dict[str, list[float]] = defaultdict(list)
    
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        
        # Skip auth for health check, docs, and static files
        if path in ("/", "/health", "/docs", "/openapi.json", "/redoc"):
            return await call_next(request)
        
        # Skip auth for OPTIONS (CORS preflight)
        if request.method == "OPTIONS":
            return await call_next(request)
        
        # Only protect /api/* routes
        if path.startswith("/api/"):
            # Check API key
            api_key = request.headers.get("X-API-Key", "")
            if api_key != self.settings.API_KEY:
                logger.warning(f"Unauthorized request to {path} from {request.client.host}")
                raise HTTPException(status_code=401, detail="Invalid or missing API key")
            
            # Rate limiting
            client_ip = request.client.host
            now = time.time()
            window = 60  # 1 minute window
            
            # Clean old entries
            self.request_counts[client_ip] = [
                t for t in self.request_counts[client_ip] if now - t < window
            ]
            
            if len(self.request_counts[client_ip]) >= self.settings.RATE_LIMIT_PER_MINUTE:
                logger.warning(f"Rate limit exceeded for {client_ip}")
                raise HTTPException(status_code=429, detail="Rate limit exceeded. Try again later.")
            
            self.request_counts[client_ip].append(now)
            logger.info(f"Authenticated request: {request.method} {path}")
        
        response = await call_next(request)
        return response
