# Day 27 — Filtering & Transforming DataFrames

Files: `day27.py`, `day27application.py`

Boolean indexing, `.isin()`, adding derived columns with `.apply()`, renaming/dropping columns, sorting, and generating a goat priority feeding list. *(Requires `pandas`.)*

## Sample Output
```text
OMAD days with 10k+ steps:
   day  steps protocol
3  Thu  11000     OMAD
6  Sun  10200     OMAD

Priority feeding list:
  goat breed  weight_kg  weight_gap_kg
Jasiri  Boer         17              8
  Damu Galla         14              4
```
