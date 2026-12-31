# Day 33 — Predictions & Model Persistence

Files: `day33.py`, `day33application.py`

Single and batch predictions, confidence scores via `predict_proba()`, saving/loading models with `joblib` and `pickle`, and wrapping predictions in reusable functions (`predict_day`, `predict_cow_yield`). *(Requires `numpy`, `scikit-learn`, and `joblib`. Note: the existing `step_goal_model.joblib` lives in `week 07/`.)*

## Sample Output
```text
Model saved.
Model serialized (saved to memory buffer)
Model loaded from buffer

Githunguri Dairy: Daily Yield Predictions
  Cow 1 (Kamau farm)
    Feed=7.2kg  Lactation day=50
    => Above 15L target (...% confidence)
```
*(Run with `scikit-learn` to see exact probabilities and recommendations.)*
