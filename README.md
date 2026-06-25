# 🛡️ SIEM Dashboard — SecureOps

An AI-powered Security Information and Event Management (SIEM) dashboard for real-time log monitoring and threat detection.

## Features

- 📊 **Live Dashboard** — Real-time stats: Critical, High, Medium, Low alerts
- 🔥 **Threat IP Tracking** — Top attacking IPs highlighted automatically
- 📋 **Log Feed** — Filter logs by severity, view all events in real-time
- ➕ **Custom Log Injection** — Add your own log lines and watch them get analyzed
- 🔄 **Auto Refresh** — Dashboard updates every 30 seconds
- 🗑️ **Log Management** — Clear or refresh logs anytime

## Tech Stack

- **Python 3.11** — Backend
- **FastAPI** — REST API
- **Uvicorn** — ASGI server
- **Vanilla HTML/CSS/JS** — Frontend dashboard (no frameworks needed)

## Project Structure

```
SIEM-Dashboard/
├── analyzer/
│   ├── log_parser.py         # Log parsing + threat keyword detection
│   └── threat_analyzer.py    # Threat summarization + analytics
├── api/
│   └── main.py               # FastAPI app + all endpoints
├── templates/
│   └── index.html            # Full dashboard UI
├── static/                   # Static assets (CSS/JS if needed)
├── requirements.txt
├── Procfile                  # Render deployment
└── render.yaml               # Render auto-config
```

## Quick Start (Local)

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/SIEM-Dashboard.git
cd SIEM-Dashboard

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn api.main:app --reload

# Open browser
# http://localhost:8000
```

## API Endpoints

| Endpoint            | Method | Description                  |
|---------------------|--------|------------------------------|
| `/`                 | GET    | Dashboard HTML               |
| `/api/logs`         | GET    | Get logs (filter by severity)|
| `/api/summary`      | GET    | Get threat summary & stats   |
| `/api/logs/add`     | POST   | Add a custom log line        |
| `/api/logs/clear`   | DELETE | Clear all logs               |
| `/api/refresh`      | GET    | Regenerate sample logs       |
| `/health`           | GET    | Health check                 |

## Deploy on Render

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → New Web Service
3. Connect your repo
4. Set Build Command: `pip install -r requirements.txt`
5. Set Start Command: `uvicorn api.main:app --host 0.0.0.0 --port $PORT`
6. Deploy! Your dashboard will be live at `https://your-app.onrender.com`

## License

MIT
