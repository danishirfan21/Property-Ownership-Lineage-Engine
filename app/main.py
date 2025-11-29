"""
Main FastAPI Application
Property Ownership Lineage Engine
"""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging
import sys
from pythonjsonlogger import jsonlogger

from app.config import settings
from app.db.neo4j_driver import neo4j_driver
from app.routers import (
    lineage_router,
    ingestion_router,
    transactions_router,
    documents_router,
)

# Configure logging
logger = logging.getLogger()
logger.setLevel(getattr(logging, settings.LOG_LEVEL))

# JSON formatter for structured logging
logHandler = logging.StreamHandler(sys.stdout)
formatter = jsonlogger.JsonFormatter(
    "%(asctime)s %(name)s %(levelname)s %(message)s"
)
logHandler.setFormatter(formatter)
logger.addHandler(logHandler)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan handler
    Manages startup and shutdown events
    """
    # Startup
    logger.info("Starting Property Ownership Lineage Engine...")
    try:
        await neo4j_driver.connect()
        logger.info("Database connection established")
    except Exception as e:
        logger.error(f"Failed to connect to database: {e}")
        raise

    yield

    # Shutdown
    logger.info("Shutting down...")
    try:
        await neo4j_driver.close()
        logger.info("Database connection closed")
    except Exception as e:
        logger.error(f"Error closing database connection: {e}")


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    ## Property Ownership Lineage Engine

    A production-grade system for tracking property ownership lineage using Neo4j graph database.

    ### Features
    - **Complete Ownership History**: Track full property ownership lineage
    - **Temporal Queries**: Query ownership at any point in time
    - **Transaction Tracking**: Record all property transactions with documents
    - **Event Timeline**: Chronological event tracking
    - **Document Management**: Link legal documents to transactions
    - **Portfolio Analysis**: View all properties owned by a person

    ### Endpoints

    **Lineage**
    - `GET /lineage/property/{property_id}` - Get property ownership lineage
    - `GET /lineage/person/{person_id}` - Get person's property portfolio
    - `GET /lineage/ownership/at-date` - Query ownership at specific date

    **Ingestion**
    - `POST /ingest/person` - Create new person
    - `POST /ingest/property` - Create new property
    - `POST /ingest/transaction` - Record transaction with ownership transfer
    - `POST /ingest/document` - Add document

    **Transactions**
    - `GET /transactions/range` - Get transactions by date range
    - `GET /transactions/property/{property_id}` - Get property transactions
    - `GET /transactions/events/property/{property_id}` - Get property events
    - `GET /transactions/events/range` - Get events by date range

    **Documents**
    - `GET /documents/property/{property_id}` - Get property documents
    - `GET /documents/{document_id}` - Get document by ID

    ### Graph Search
    - `GET /graph/search` - Search across graph (coming soon)

    ---

    Built with FastAPI + Neo4j + Python
    """,
    debug=settings.DEBUG,
    lifespan=lifespan,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc) if settings.DEBUG else "An error occurred",
        },
    )


# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """
    Health check endpoint

    Returns:
    - Application status
    - Database connectivity
    """
    db_healthy = await neo4j_driver.health_check()

    return {
        "status": "healthy" if db_healthy else "unhealthy",
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "database": {
            "connected": db_healthy,
            "uri": settings.NEO4J_URI,
        },
    }


# Root endpoint
@app.get("/", tags=["Root"])
async def root():
    """
    Root endpoint

    Returns API information
    """
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": "Property Ownership Lineage Engine - Neo4j + FastAPI",
        "documentation": "/docs",
        "health": "/health",
    }


# Include routers
app.include_router(lineage_router)
app.include_router(ingestion_router)
app.include_router(transactions_router)
app.include_router(documents_router)


# Graph search endpoint (placeholder for advanced queries)
@app.get("/graph/search", tags=["Search"])
async def graph_search(q: str):
    """
    Search across the graph

    Query Parameters:
    - q: Search query string

    Note: This is a placeholder endpoint for future implementation
    """
    return {
        "query": q,
        "message": "Graph search coming soon",
        "suggestion": "Use specific endpoints like /lineage/property/{id} for now",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.API_RELOAD,
        log_level=settings.LOG_LEVEL.lower(),
    )
