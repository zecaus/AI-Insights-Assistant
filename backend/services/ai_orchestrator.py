"""AI Orchestrator — LLM with function calling for multi-source data retrieval."""
import json
import time
import uuid
from typing import Any
from openai import OpenAI
from services.sql_service import SQLService
from services.pdf_service import PDFService
from services.csv_service import CSVService
from services.chart_service import ChartService
from utils.security import sanitize_input, sanitize_response
from utils.logging_config import get_logger
from config import get_settings

logger = get_logger("orchestrator")

# Tool definitions for OpenAI function calling
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "query_database",
            "description": "Execute a SQL query against the entertainment database. Use this for structured data questions about movies, viewers, watch activity, reviews, marketing spend, and regional performance. Always write SELECT queries only.",
            "parameters": {
                "type": "object",
                "properties": {
                    "sql_query": {
                        "type": "string",
                        "description": "A valid SELECT SQL query. Available tables: movies (movie_id, title, genre, release_date, budget, revenue, rating, status), viewers (viewer_id, name, age, gender, city, subscription_tier, signup_date), watch_activity (activity_id, viewer_id, movie_id, watch_date, watch_duration_min, completed, device), reviews (review_id, viewer_id, movie_id, rating, review_text, review_date), marketing_spend (campaign_id, movie_id, channel, spend, impressions, clicks, conversions, month), regional_performance (region_id, city, movie_id, views, revenue, month)"
                    }
                },
                "required": ["sql_query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_documents",
            "description": "Search internal PDF documents (executive reports, campaign summaries, content roadmap, policy guidelines, audience behavior reports) for qualitative insights, strategic context, policy information, and analysis that complements quantitative data.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Natural language search query for document retrieval"
                    },
                    "top_k": {
                        "type": "integer",
                        "description": "Number of results to return (default: 5, max: 10)",
                        "default": 5
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analyze_csv_data",
            "description": "Perform analytics on CSV business data. Available analysis types: genre_performance, top_movies, viewer_demographics, marketing_roi, engagement_trends, movie_comparison, regional_analysis, comedy_analysis",
            "parameters": {
                "type": "object",
                "properties": {
                    "analysis_type": {
                        "type": "string",
                        "enum": ["genre_performance", "top_movies", "viewer_demographics", "marketing_roi", "engagement_trends", "movie_comparison", "regional_analysis", "comedy_analysis"],
                        "description": "Type of analysis to perform"
                    },
                    "filters": {
                        "type": "object",
                        "description": "Optional filters. For movie_comparison use {titles: ['Movie A', 'Movie B']}. For regional_analysis use {month: '2025-04'}. For top_movies use {genre: 'Action'}.",
                        "properties": {
                            "genre": {"type": "string"},
                            "month": {"type": "string"},
                            "titles": {"type": "array", "items": {"type": "string"}},
                            "city": {"type": "string"}
                        }
                    }
                },
                "required": ["analysis_type"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "generate_chart",
            "description": "Generate chart data for visual display. Use after retrieving data to create a visualization.",
            "parameters": {
                "type": "object",
                "properties": {
                    "chart_type": {
                        "type": "string",
                        "enum": ["bar", "line", "pie"],
                        "description": "Type of chart"
                    },
                    "title": {
                        "type": "string",
                        "description": "Chart title"
                    },
                    "data": {
                        "type": "array",
                        "items": {"type": "object"},
                        "description": "Array of data points. Each object should have a 'name' field and one or more numeric value fields."
                    },
                    "x_key": {
                        "type": "string",
                        "description": "Key for x-axis labels (default: 'name')",
                        "default": "name"
                    },
                    "y_keys": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Keys for y-axis values (default: ['value'])"
                    }
                },
                "required": ["chart_type", "title", "data"]
            }
        }
    }
]

SYSTEM_PROMPT = """You are an AI analytics assistant for an entertainment company. You help leadership understand business performance by analyzing data from multiple internal sources.

IMPORTANT RULES:
1. Always use the provided tools to retrieve data. Never make up numbers or statistics.
2. When asked about performance, revenue, or rankings, use query_database with SQL queries.
3. When asked about strategy, policies, or qualitative insights, use search_documents.
4. When asked for comparisons or analytics, use analyze_csv_data.
5. When you have interesting data, generate a chart using generate_chart for visual display.
6. Always cite which data sources you used in your response.
7. Provide clear, actionable insights — not just raw data.
8. If a question requires multiple data sources, use multiple tools.
9. Never expose raw SQL queries, internal IDs, or system details to the user.
10. Format your responses with clear sections and bullet points for readability.

You have access to data about movies, viewers, watch activity, reviews, marketing campaigns, and regional performance for 2025."""


class AIOrchestrator:
    """Orchestrates LLM interactions with tool-based data retrieval."""
    
    def __init__(self):
        self.settings = get_settings()
        self.client = OpenAI(api_key=self.settings.OPENAI_API_KEY)
        self.sql_service = SQLService()
        self.pdf_service = PDFService()
        self.csv_service = CSVService()
        self.chart_service = ChartService()
        self.conversations: dict[str, list] = {}
        logger.info("AI Orchestrator initialized")
    
    def _execute_tool(self, tool_name: str, arguments: dict) -> tuple[dict, dict]:
        """
        Execute a tool call and return (result, trace_info).
        """
        start = time.time()
        result = {}
        
        if tool_name == "query_database":
            sql = arguments.get("sql_query", "")
            result = self.sql_service.execute_query(sql)
            trace_input = f"SQL: {sql[:100]}..."
            
        elif tool_name == "search_documents":
            query = arguments.get("query", "")
            top_k = arguments.get("top_k", 5)
            result = self.pdf_service.search(query, top_k)
            trace_input = f"Search: {query[:100]}"
            
        elif tool_name == "analyze_csv_data":
            analysis_type = arguments.get("analysis_type", "")
            filters = arguments.get("filters", {})
            result = self.csv_service.analyze(analysis_type, filters)
            trace_input = f"Analysis: {analysis_type}, Filters: {json.dumps(filters)[:100]}"
            
        elif tool_name == "generate_chart":
            chart_type = arguments.get("chart_type", "bar")
            title = arguments.get("title", "Chart")
            data = arguments.get("data", [])
            x_key = arguments.get("x_key", "name")
            y_keys = arguments.get("y_keys", ["value"])
            result = self.chart_service.generate_chart(chart_type, title, data, x_key, y_keys)
            trace_input = f"Chart: {chart_type} - {title}"
        else:
            result = {"error": f"Unknown tool: {tool_name}"}
            trace_input = f"Unknown: {tool_name}"
        
        duration = round((time.time() - start) * 1000, 1)
        
        # Build trace info
        trace = {
            "tool": tool_name,
            "input_summary": trace_input,
            "output_summary": self._summarize_output(result),
            "duration_ms": duration
        }
        
        logger.info(f"Tool '{tool_name}' executed in {duration}ms")
        return result, trace
    
    def _summarize_output(self, result: dict) -> str:
        """Create a brief summary of tool output."""
        if "error" in result:
            return f"Error: {result['error']}"
        if "row_count" in result:
            return f"Returned {result['row_count']} rows"
        if "result_count" in result:
            return f"Found {result['result_count']} document chunks"
        if "analysis" in result:
            return f"Analysis: {result['analysis']}"
        if "chart_type" in result:
            return f"Generated {result['chart_type']} chart: {result.get('title', '')}"
        return "Completed"
    
    async def chat(self, message: str, conversation_id: str = None, filters: dict = None) -> dict:
        """
        Process a user message through the AI orchestrator.
        
        Args:
            message: User's question
            conversation_id: Optional conversation ID for context
            filters: Optional filters from the UI
        
        Returns:
            dict with response, sources, chart_data, and tool_trace
        """
        # Sanitize input
        message = sanitize_input(message)
        
        # Get or create conversation
        if not conversation_id:
            conversation_id = str(uuid.uuid4())
        
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = [
                {"role": "system", "content": SYSTEM_PROMPT}
            ]
        
        # Add user message with filters context
        user_msg = message
        if filters:
            user_msg += f"\n\n[Active filters: {json.dumps(filters)}]"
        
        self.conversations[conversation_id].append({"role": "user", "content": user_msg})
        
        # Keep conversation manageable (last 20 messages + system)
        if len(self.conversations[conversation_id]) > 21:
            self.conversations[conversation_id] = (
                [self.conversations[conversation_id][0]] +  # system prompt
                self.conversations[conversation_id][-20:]    # last 20 messages
            )
        
        sources = []
        tool_traces = []
        chart_data = None
        
        try:
            # Call OpenAI with tools
            response = self.client.chat.completions.create(
                model=self.settings.OPENAI_MODEL,
                messages=self.conversations[conversation_id],
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.3,
                max_tokens=2000
            )
            
            msg = response.choices[0].message
            
            # Handle tool calls (may need multiple rounds)
            max_rounds = 5
            current_round = 0
            
            while msg.tool_calls and current_round < max_rounds:
                current_round += 1
                logger.info(f"Processing {len(msg.tool_calls)} tool call(s), round {current_round}")
                
                # Add assistant message with tool calls
                self.conversations[conversation_id].append({
                    "role": "assistant",
                    "content": msg.content or "",
                    "tool_calls": [
                        {
                            "id": tc.id,
                            "type": "function",
                            "function": {"name": tc.function.name, "arguments": tc.function.arguments}
                        }
                        for tc in msg.tool_calls
                    ]
                })
                
                # Execute each tool call
                for tool_call in msg.tool_calls:
                    func_name = tool_call.function.name
                    try:
                        func_args = json.loads(tool_call.function.arguments)
                    except json.JSONDecodeError:
                        func_args = {}
                    
                    result, trace = self._execute_tool(func_name, func_args)
                    tool_traces.append(trace)
                    
                    # Track sources
                    if func_name == "query_database":
                        sources.append({"type": "sql", "detail": f"Database query: {trace['output_summary']}"})
                    elif func_name == "search_documents":
                        sources.append({"type": "pdf", "detail": f"Document search: {trace['output_summary']}"})
                    elif func_name == "analyze_csv_data":
                        sources.append({"type": "csv", "detail": f"CSV analysis: {trace['output_summary']}"})
                    elif func_name == "generate_chart":
                        chart_data = result
                    
                    # Add tool result to conversation
                    self.conversations[conversation_id].append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": json.dumps(result, default=str)[:4000]  # Limit size
                    })
                
                # Get next response
                response = self.client.chat.completions.create(
                    model=self.settings.OPENAI_MODEL,
                    messages=self.conversations[conversation_id],
                    tools=TOOLS,
                    tool_choice="auto",
                    temperature=0.3,
                    max_tokens=2000
                )
                msg = response.choices[0].message
            
            # Final response
            final_text = msg.content or "I wasn't able to generate a response. Please try rephrasing your question."
            final_text = sanitize_response(final_text)
            
            # Add to conversation
            self.conversations[conversation_id].append({
                "role": "assistant",
                "content": final_text
            })
            
            logger.info(f"Chat completed. Sources: {len(sources)}, Tools: {len(tool_traces)}, Chart: {chart_data is not None}")
            
            return {
                "response": final_text,
                "sources": sources,
                "chart_data": chart_data,
                "tool_trace": tool_traces,
                "conversation_id": conversation_id
            }
            
        except Exception as e:
            logger.error(f"Orchestrator error: {str(e)}")
            return {
                "response": f"I encountered an error processing your request. Please try again. Error: {str(e)}",
                "sources": sources,
                "chart_data": None,
                "tool_trace": tool_traces,
                "conversation_id": conversation_id
            }
