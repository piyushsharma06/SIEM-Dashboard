from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from pathlib import Path
from analyzer.log_parser import generate_sample_logs, parse_log_line
from analyzer.threat_analyzer import analyze_logs

app = FastAPI(title="SIEM Dashboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# In-memory log store
log_store = generate_sample_logs(60)


class LogInput(BaseModel):
    line: str


@app.get("/", response_class=HTMLResponse)
def dashboard():
    html_path = Path("templates/index.html")
    return HTMLResponse(content=html_path.read_text(), status_code=200)


@app.get("/api/logs")
def get_logs(
    severity: str = Query(default=None),
    limit: int = Query(default=50),
):
    filtered = log_store
    if severity:
        filtered = [l for l in log_store if l["severity"] == severity]
    return {"logs": filtered[:limit], "total": len(filtered)}


@app.get("/api/summary")
def get_summary():
    return analyze_logs(log_store)


@app.post("/api/logs/add")
def add_log(payload: LogInput):
    parsed = parse_log_line(payload.line)
    parsed["id"] = len(log_store) + 1
    log_store.insert(0, parsed)
    return {"message": "Log added", "log": parsed}


@app.delete("/api/logs/clear")
def clear_logs():
    log_store.clear()
    return {"message": "All logs cleared"}


@app.get("/api/refresh")
def refresh_logs():
    log_store.clear()
    log_store.extend(generate_sample_logs(60))
    return {"message": "Logs refreshed", "total": len(log_store)}


@app.get("/health")
def health():
    return {"status": "ok"}
