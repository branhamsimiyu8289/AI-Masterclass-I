# Check-In FastAPI Backend

File: `main.py`

FastAPI service exposing `GET /api/checkins` and `POST /api/checkins` with CORS enabled and Pydantic `model_dump()` serialization. Run with `uvicorn main:app --reload`.

## Sample Output
```json
{
  "success": true,
  "stored": {
    "name": "Brian Otieno",
    "sleep": 7.5,
    "water": 9,
    "steps": 11240,
    "hit_goal": true
  }
}
```
