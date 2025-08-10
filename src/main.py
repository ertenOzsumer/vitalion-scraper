import os, structlog
from fastapi import FastAPI, Request, Depends, HTTPException, Form
from fastapi.responses import HTMLResponse, JSONResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from .storage import db
from .scheduler import scheduler, trigger_all_sources
from .delivery import deliver_assignment
from .storage.crud import recent_jobs, list_assignments, get_assignment
from starlette.middleware.cors import CORSMiddleware

log = structlog.get_logger(__name__)

app = FastAPI(title="Vitalion Assignment Scraper")
templates = Jinja2Templates(directory="templates")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

@app.on_event("startup")
async def on_startup():
    db.init()  # create engine/session
    scheduler.start()

@app.get("/health")
async def health():
    return {"ok": True}

class RunResponse(BaseModel):
    started: bool

@app.post("/run", response_model=RunResponse)
async def run_now():
    scheduler.submit(trigger_all_sources)
    return {"started": True}

@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    jobs = recent_jobs(limit=10)
    items = list_assignments(limit=20)
    return templates.TemplateResponse("index.html", {"request": request, "jobs": jobs, "items": items})

@app.get("/jobs/recent")
async def jobs_recent():
    return JSONResponse(recent_jobs(limit=25))

@app.get("/assignments")
async def assignments(limit: int = 50, offset: int = 0):
    return JSONResponse(list_assignments(limit=limit, offset=offset))

@app.post("/deliver/{assignment_id}")
async def redeliver(assignment_id: str):
    a = get_assignment(assignment_id)
    if not a:
        raise HTTPException(status_code=404, detail="Not found")
    ok, info = deliver_assignment(a)
    return {"ok": ok, "info": info}
