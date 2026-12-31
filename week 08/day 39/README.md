# Day 39 — Full-Stack Check-In API

Files: `day39.py` (FastAPI backend), `day39.js` (frontend fetch client)

Minimal FastAPI backend exposing `GET /api/checkins` and `POST /api/checkins` with CORS enabled, paired with a JS client that submits form data or prints stored check-ins when run via Node. *(Run backend with `uvicorn day39:app --reload`.)*

## Sample Output
```text
Loaded 1 check-in(s) from http://127.0.0.1:8000
[
  {
    "name": "Brian Otieno",
    "sleep": 7.5,
    "water": 9,
    "steps": 11240,
    "hit_goal": true
  }
]
```
*(If the backend isn't running, `day39.js` logs `Could not connect to http://127.0.0.1:8000. Is Uvicorn running?`)*
