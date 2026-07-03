from fastapi import FastAPI

from app.api.routes.ticket_types import router as ticket_type_router
from app.api.routes.role import router as role_router

app = FastAPI(
    title="Tourism Ticketing System",
    version="1.0.0",
    description="Backend API for the Tourism Ticketing Counter System"
)

# Register API Routes
app.include_router(ticket_type_router)
app.include_router(role_router)


@app.get("/")
def home():
    return {
        "application": "Tourism Ticketing System",
        "status": "Running",
        "version": "1.0.0"
    }