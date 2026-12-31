# Week 7 Project 2 — CSV-Backed SMP Coach

Files: `week7project2.py`, `smp_log.csv`, `smp_coach_model.pkl`

Loads training data from `smp_log.csv`, trains and saves a `RandomForestClassifier` with `joblib`, and requests coaching feedback from OpenAI (with a local fallback message). *(Requires `pandas`, `numpy`, `scikit-learn`, `joblib`, `openai`, and `python-dotenv`.)*

## Sample Output
```text
Test Day
Hit Goal: True
Confidence: ...%
Coaching: Model predicts HIT GOAL with ...% confidence. Focus on sleep, hydration, and strength training.
```
*(When `OPENAI_API_KEY` is configured and reachable, `Coaching` comes from `gpt-4o` instead of the fallback.)*
