from __future__ import annotations

from fastapi import FastAPI

from searchmarket.api.routes import health, reviews, services, sources, users
from searchmarket.services.logging_setup import configure_logger

configure_logger("fastapi-app")

app = FastAPI(title="SearchMarket", version="0.1.0", docs_url="/docs")
app.include_router(health.router)
app.include_router(sources.router)
app.include_router(services.router)
app.include_router(reviews.router)
app.include_router(users.router)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "SearchMarket API"}
