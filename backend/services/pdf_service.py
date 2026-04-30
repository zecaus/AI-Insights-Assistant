"""PDF Search Service — Semantic search over internal documents using ChromaDB."""
import os
from typing import Any
from utils.logging_config import get_logger
from config import get_settings

logger = get_logger("pdf_service")


class PDFService:
    """Service for semantic search over PDF documents stored in ChromaDB."""
    
    def __init__(self):
        self.settings = get_settings()
        self.collection = None
        self._init_chroma()
    
    def _init_chroma(self):
        """Initialize ChromaDB connection."""
        try:
            import chromadb
            client = chromadb.PersistentClient(path=self.settings.CHROMA_PERSIST_DIR)
            self.collection = client.get_or_create_collection(
                name=self.settings.CHROMA_COLLECTION,
                metadata={"hnsw:space": "cosine"}
            )
            doc_count = self.collection.count()
            logger.info(f"ChromaDB initialized. Collection '{self.settings.CHROMA_COLLECTION}' has {doc_count} documents.")
        except Exception as e:
            logger.error(f"ChromaDB initialization failed: {e}")
            self.collection = None
    
    def search(self, query: str, top_k: int = 5) -> dict[str, Any]:
        """
        Search internal documents for relevant content.
        
        Args:
            query: Natural language search query
            top_k: Number of results to return
            
        Returns:
            dict with 'results' list containing matched chunks and metadata
        """
        if not self.collection or self.collection.count() == 0:
            logger.warning("ChromaDB collection is empty or not initialized")
            return {
                "results": [],
                "query": query,
                "message": "No documents indexed yet. Run seed_vectors.py to ingest PDFs."
            }
        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=min(top_k, 10)  # Cap at 10 for safety
            )
            
            formatted = []
            if results and results["documents"]:
                for i, doc in enumerate(results["documents"][0]):
                    meta = results["metadatas"][0][i] if results["metadatas"] else {}
                    distance = results["distances"][0][i] if results["distances"] else None
                    formatted.append({
                        "content": doc,
                        "source": meta.get("source", "Unknown"),
                        "page": meta.get("page", "N/A"),
                        "relevance_score": round(1 - (distance or 0), 3)
                    })
            
            logger.info(f"PDF search returned {len(formatted)} results for: '{query[:50]}...'")
            return {
                "results": formatted,
                "query": query,
                "result_count": len(formatted)
            }
            
        except Exception as e:
            logger.error(f"PDF search error: {e}")
            return {"results": [], "query": query, "error": str(e)}
    
    def get_available_documents(self) -> list[str]:
        """List all indexed documents."""
        if not self.collection:
            return []
        try:
            all_meta = self.collection.get()
            sources = set()
            if all_meta and all_meta["metadatas"]:
                for meta in all_meta["metadatas"]:
                    sources.add(meta.get("source", "Unknown"))
            return sorted(sources)
        except Exception:
            return []
