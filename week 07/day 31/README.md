# Day 31 — Intro to Machine Learning

Files: `day31` (Python script without `.py` extension), `day31appication.py`

Training a `LinearRegression` model for step-count prediction and a `RandomForestClassifier` for binary goal classification (plus an egg-production classifier in `day31appication.py`). *(Requires `numpy` and `scikit-learn`.)*

## Sample Output
```text
Features shape: (28, 2)
Labels shape:   (28,)
Training rows: 22
Test rows:     6

Label distribution (1=hit goal, 0=missed):
  Hit goal:  12/28 days
  Missed:    16/28 days
```
*(Exact R²/accuracy scores and predictions are printed when run with `scikit-learn`.)*
