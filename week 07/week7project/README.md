# Week 7 Project — SMP Performance Coach

File: `week7project.py`

Trains a `RandomForestClassifier` on 28 days of SMP data, predicts 10k-step goal achievement, and pairs predictions with coaching feedback (including a simulated coaching layer). *(Requires `numpy`, `scikit-learn`, `openai`, and `python-dotenv`.)*

## Sample Output
```text
==============================================================
    SMP PERFORMANCE COACH  |  DAILY REPORTS
==============================================================
Day 29
  Outcome:  HIT GOAL (...% confidence)
  Inputs:   sleep=8.0h  water=10gl  bench=92kg
  Coach:    Strong inputs, strong output. Baseline is locked in. Keep this pattern consistent.
```
*(Run with `scikit-learn` to see exact accuracy, feature importances, and summary stats.)*
