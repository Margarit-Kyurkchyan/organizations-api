import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from starlette.middleware.cors import CORSMiddleware

from alembic import command
from alembic.config import Config as AlembicConfig
from alembic.script import ScriptDirectory
from app.api.routes import activities as routes_activities
from app.api.routes import buildings as routes_buildings
from app.api.routes import organizations as routes_organizations
from app.api.routes import search as routes_search
from app.core.config import settings
from app.services.activity import ActivityService
from app.services.building import BuildingService
from app.services.organization import OrganizationService
from app.services.search import SearchService

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    if settings.migrate_on_start:
        cfg = AlembicConfig("alembic.ini")
        script = ScriptDirectory.from_config(cfg)
        if script.get_heads():
            command.upgrade(cfg, "head")

    activity_service = ActivityService()
    building_service = BuildingService()
    organization_service = OrganizationService()
    search_service = SearchService(activity_service, organization_service)

    app.state.activity_service = activity_service
    app.state.building_service = building_service
    app.state.organization_service = organization_service
    app.state.search_service = search_service

    yield


app = FastAPI(title="Organizations Directory API", version="0.1.0", lifespan=lifespan)


@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    logger.info(
        f"Request: {request.method} {request.url.path} - Execution time: {process_time:.4f} sec"
    )
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["X-Process-Time"],
)

app.include_router(routes_buildings.router)
app.include_router(routes_activities.router)
app.include_router(routes_organizations.router)
app.include_router(routes_search.router)


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok"}
