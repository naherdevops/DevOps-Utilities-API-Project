# Application Entry Point

from app.api import app
import uvicorn

if __name__ == "__main__":
    # ASGI Web Server
    uvicorn.run(
        "app.api:app", 
        host="127.0.0.1", # or 0.0.0.0 for public access
        port=8000,
        reload=True
    )
    