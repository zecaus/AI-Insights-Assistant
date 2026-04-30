"""Security utilities — input validation, SQL sanitization, PII detection."""
import re
from utils.logging_config import get_logger

logger = get_logger("security")

# Allowed SQL tables and operations
ALLOWED_TABLES = {"movies", "viewers", "watch_activity", "reviews", "marketing_spend", "regional_performance"}
FORBIDDEN_KEYWORDS = {"DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "CREATE", "TRUNCATE", "EXEC", "EXECUTE", "--", ";--"}

# PII patterns
PII_PATTERNS = [
    (r'\b\d{3}-\d{2}-\d{4}\b', '[SSN_REDACTED]'),           # SSN
    (r'\b\d{16}\b', '[CARD_REDACTED]'),                       # Credit card
    (r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL_REDACTED]'),  # Email
    (r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE_REDACTED]'),  # Phone
]


def validate_sql_query(sql: str) -> tuple[bool, str]:
    """
    Validate SQL query for safety.
    Returns (is_valid, reason).
    """
    sql_upper = sql.upper().strip()
    
    # Must be a SELECT statement
    if not sql_upper.startswith("SELECT"):
        logger.warning(f"Blocked non-SELECT query: {sql[:50]}...")
        return False, "Only SELECT queries are allowed."
    
    # Check for forbidden keywords
    for keyword in FORBIDDEN_KEYWORDS:
        if keyword in sql_upper:
            logger.warning(f"Blocked query with forbidden keyword '{keyword}': {sql[:50]}...")
            return False, f"Query contains forbidden keyword: {keyword}"
    
    # Check for subqueries that might be destructive
    if sql_upper.count("(") > 3:
        logger.warning(f"Blocked deeply nested query: {sql[:50]}...")
        return False, "Query is too complex (deeply nested)."
    
    logger.info(f"SQL query validated: {sql[:80]}...")
    return True, "Query is valid."


def sanitize_input(text: str) -> str:
    """Remove potentially dangerous characters from user input."""
    # Remove control characters
    text = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', text)
    # Limit length
    return text[:2000]


def filter_pii(text: str) -> str:
    """Detect and redact PII from text before sending to user."""
    filtered = text
    for pattern, replacement in PII_PATTERNS:
        matches = re.findall(pattern, filtered)
        if matches:
            logger.warning(f"PII detected and redacted: {len(matches)} occurrence(s)")
            filtered = re.sub(pattern, replacement, filtered)
    return filtered


def sanitize_response(response: str) -> str:
    """Full response sanitization pipeline."""
    response = filter_pii(response)
    return response
