# Secure AI Insights Assistant

A full-stack, secure, AI-powered internal analytics assistant for a fictional entertainment company (Nova Entertainment Group).

This system combines structured data from an SQLite database, unstructured data from PDF reports (via ChromaDB), and CSV business data to provide actionable insights, charts, and analysis using OpenAI's function calling architecture.

## Architecture Overview

```mermaid
graph TB
    subgraph Frontend ["Frontend (React + Vite)"]
        Chat[Chat Panel]
        Insights[Insights Panel]
        Charts[Charts / Recharts]
        History[Query History]
        Filters[Filters / Selectors]
    end

    subgraph Backend ["Backend (FastAPI)"]
        API[REST API Layer]
        Auth[API Key Auth Middleware]
        Orchestrator[AI Orchestrator]
        
        subgraph Tools ["Tool Registry"]
            SQLTool[SQL Query Tool]
            PDFTool[PDF Search Tool]
            CSVTool[CSV Analytics Tool]
            ChartTool[Chart Data Tool]
        end
        
        subgraph Data ["Data Layer"]
            SQLite[(SQLite DB)]
            ChromaDB[(ChromaDB Vector Store)]
            CSVFiles[CSV Files on Disk]
        end
    end

    subgraph AI ["AI Layer"]
        LLM[OpenAI GPT-4o-mini]
    end

    Chat -->|HTTP| API
    API --> Auth
    Auth --> Orchestrator
    Orchestrator -->|Function Calling| Tools
    Orchestrator <-->|Chat Completions| LLM
    SQLTool --> SQLite
    PDFTool --> ChromaDB
    CSVTool --> CSVFiles
    Charts -.->|Rendered from| ChartTool
    Insights -.->|Populated by| Orchestrator
```

## Features

- **Multi-Source Retrieval:** Seamlessly queries SQL (SQLite), semantic search (ChromaDB), and Pandas (CSV).
- **Tool-Based AI Orchestration:** Uses `gpt-4o-mini` with strict function calling. The AI proposes actions, and the backend securely validates and executes them.
- **Generative UI:** AI can generate Recharts-compatible JSON data that is rendered dynamically in an Insights Panel.
- **Security:**
  - Strict SQL validation (read-only, parameterized queries, forbidden keywords).
  - PII Detection and Redaction.
  - API Key Authentication & Rate Limiting.
- **Premium UI:** Dark-mode, glassmorphism UI built with React, Vite, and raw CSS.

## Prerequisites

- Docker and Docker Compose
- Or Python 3.11+ and Node.js 20+ (for manual setup)
- OpenAI API Key

## Setup Instructions

### Option 1: Docker Compose (Recommended)

1. Clone the repository and navigate to the project directory.
2. Provide your OpenAI API key.
   - For Windows CMD/PowerShell: `$env:OPENAI_API_KEY="your-api-key"`
   - For Linux/Mac: `export OPENAI_API_KEY="your-api-key"`
3. Run the application:
   ```bash
   docker-compose up --build
   ```
4. Access the frontend at `http://localhost:5173` and the backend API docs at `http://localhost:8000/docs`.

### Option 2: Manual Setup

#### Backend Setup
1. Open a terminal and navigate to the `backend` directory.
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your OpenAI API key in `backend/.env` (copy from `.env.example`).
4. Generate the SQLite database and ChromaDB vectors (This is already done in the repository, but you can run it again):
   ```bash
   python data/seed_database.py
   python data/seed_vectors.py
   ```
5. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup
1. Open a new terminal and navigate to the `frontend` directory.
2. Install Node dependencies:
   ```bash
   npm install
   npm install recharts
   ```
3. Start the Vite development server:
   ```bash
   npm run dev
   ```

## Example Questions to Try

1. **"Which titles performed best in 2025?"** (Uses SQL)
2. **"Why is Stellar Run trending recently?"** (Uses SQL + PDF semantic search)
3. **"Compare Dark Orbit vs Last Kingdom."** (Uses CSV Analytics + Chart Generation)
4. **"Which city had the strongest engagement last month?"** (Uses SQL Regional Data + Chart)
5. **"What explains weak comedy performance?"** (Uses PDF Executive Report + CSV Analytics)
6. **"What recommendations would you give for leadership?"** (Uses all sources combined)

## Assumptions & Trade-offs

1. **Database:** SQLite is used instead of PostgreSQL for simplicity and ease of setup in a demo environment. Concurrency is limited, but sufficient for read-heavy analytics.
2. **Vector Store:** ChromaDB is used as an embedded vector store. This removes the need for an external service like Pinecone, keeping the project self-contained.
3. **Security Model:** The LLM generates SQL queries, but the execution layer is strictly read-only (`mode=ro`), validates for forbidden keywords (DROP, DELETE), and enforces a `LIMIT`.
4. **UI Architecture:** We chose vanilla CSS and basic React state over a heavy library like Tailwind or Redux to demonstrate core engineering fundamentals and keep dependencies light.

## Evaluation Criteria Addressed
- **Architecture:** Decoupled AI orchestrator and secure tool registry.
- **Backend:** FastAPI, async routing, robust data ingestion scripts.
- **AI/Multi-source:** OpenAI Function Calling combining SQL, ChromaDB, and Pandas.
- **Frontend:** React, Vite, Recharts, Custom CSS with generative UI components.
- **Security:** API Key Auth, SQL sanitization, PII filtering.
