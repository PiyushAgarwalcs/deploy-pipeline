# One-Click Deploy Pipeline

A production-ready CI/CD pipeline built with FastAPI, Docker, and GitHub Actions.

**Pipeline:** `push to GitHub` → `lint` → `test` → `build Docker image` → `deploy` → `health check` → `auto-rollback if broken`

---

## Project Structure

```
deploy-pipeline/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app entry point
│   └── routes.py        # API routes (CRUD for items)
├── tests/
│   ├── __init__.py
│   └── test_main.py     # 12 pytest tests
├── .github/
│   └── workflows/
│       └── ci.yml       # Full CI/CD pipeline
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .flake8
└── README.md
```

---

## Quick Start (Local)

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/deploy-pipeline.git
cd deploy-pipeline

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Copy env file
copy .env.example .env

# 5. Run the app
uvicorn app.main:app --reload

# App is live at http://localhost:8000
# API docs at  http://localhost:8000/docs
```

---

## Run Tests

```bash
pytest tests/ -v
```

---

## Run with Docker

```bash
docker-compose up --build
```

---

## Environments (Branch → Port mapping)

| Branch | Environment | Port |
|--------|-------------|------|
| main   | Production  | 8000 |
| stage  | Staging     | 8001 |
| dev    | Development | 8002 |

---

## Pipeline Flow

```
git push
    │
    ▼
[test job]  ← runs on GitHub's cloud servers
    ├── flake8 lint
    ├── pytest (12 tests)
    └── coverage report
         │
         ▼ (only if tests pass)
[build job]
    ├── docker build
    ├── tag with git SHA
    └── upload as artifact
         │
         ▼ (only if build passes)
[deploy job]  ← runs on YOUR LAPTOP
    ├── download artifact
    ├── tag current image as :previous (rollback point)
    ├── stop old container
    ├── start new container
    ├── health check /health endpoint
    └── if health check fails → auto rollback to :previous
```

---

## GitHub Actions Setup (Self-Hosted Runner)

1. Go to your GitHub repo
2. Settings → Actions → Runners → **New self-hosted runner**
3. Choose: **Windows**
4. Follow the commands shown in GitHub (copy-paste into PowerShell)
5. Run `./run.cmd` to start the runner

The runner must be running on your laptop whenever you push code.

---

## GitHub Secrets Required

Go to: Settings → Secrets → Actions → New repository secret

| Secret | Value |
|--------|-------|
| `SECRET_KEY` | Any random string (e.g. `mysupersecret123`) |

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Welcome message |
| GET | `/health` | Health check (used by CI) |
| GET | `/items/` | Get all items |
| POST | `/items/` | Create new item |
| GET | `/items/{id}` | Get item by ID |
| PUT | `/items/{id}` | Update item |
| DELETE | `/items/{id}` | Delete item |

---

## Demo Script

1. Show GitHub repo + green CI badge
2. Make a small change (e.g. update version in `/health`)
3. `git add . && git commit -m "demo change" && git push origin main`
4. Show GitHub Actions tab — watch lint → test → build → deploy run live
5. Open `http://localhost:8000` — show the change is live
6. Push broken code → show rollback triggering in Actions logs
7. Show `http://localhost:8001` (stage) and `http://localhost:8002` (dev)
