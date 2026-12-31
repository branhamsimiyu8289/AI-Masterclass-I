# AI Masterclass I

![Weeks](https://img.shields.io/badge/Curriculum-10%20Weeks-blue)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-F7DF1E?logo=javascript&logoColor=black)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/ML-scikit--learn-F7931E?logo=scikitlearn&logoColor=white)

A complete 10-week, hands-on portfolio documenting the progression from first `print()` statements in Python to data pipelines, analytics with pandas and NumPy, machine learning classifiers, OpenAI-style coaching tools, full-stack JavaScript + FastAPI web apps, Git automation, and freelance business tooling.

Every week includes clean organization and documentation:
- **Weeks 01–03** contain a consolidated `README.md` per week with sample outputs for each script.
- **Weeks 04–10** place each day, exercise, gate, assignment, and project in its own dedicated folder with its own `README.md` and sample output.

---

## Learning Roadmap

```mermaid
flowchart LR
  W1["W01: Python Foundations"] --> W2["W02: Structures & Functions"]
  W2 --> W3["W03: Health Report Project"]
  W3 --> W4["W04: Files, JSON & CSV"]
  W4 --> W5["W05: APIs & Pipelines"]
  W5 --> W6["W06: pandas & NumPy"]
  W6 --> W7["W07: ML & AI Coaching"]
  W7 --> W8["W08: JS, DOM & FastAPI"]
  W8 --> W9["W09: Git & GitHub"]
  W9 --> W10["W10: Portfolio & Freelancing"]
```

---

## Featured Submodule Projects

Four capstone/standalone repositories are linked inside this repo via [`.gitmodules`](.gitmodules):

| Project | Week | Folder | Repository |
| :--- | :---: | :--- | :--- |
| **Data Dashboard** | 05 | [`week 05/data-dashboard-`](week%2005/data-dashboard-/) | [branhamsimiyu8289/data-dashboard-](https://github.com/branhamsimiyu8289/data-dashboard-) |
| **Data Analysis Report** | 06 | [`week 06/data-analysis`](week%2006/data-analysis/) | [branhamsimiyu8289/data-analysis](https://github.com/branhamsimiyu8289/data-analysis) |
| **Amerix Health Advisor** | 08 | [`week 08/amerix-health-app`](week%2008/amerix-health-app/) | [branhamsimiyu8289/amerix-health-app](https://github.com/branhamsimiyu8289/amerix-health-app) |
| **SMP Tracker** | 08 | [`week 08/smp-tracker`](week%2008/smp-tracker/) | [branhamsimiyu8289/smp-tracker](https://github.com/branhamsimiyu8289/smp-tracker) |

---

## Curriculum Index

### [Week 01 — Python Foundations](week%2001/README.md)
Printing, variables, f-strings, arithmetic operators, conditionals, `for`/`while` loops, and lists.
- **Scripts:** `day1.py` – `day7.py`

### [Week 02 — Dictionaries, Functions & Modules](week%2002/README.md)
Dictionaries, lists of dicts, contact books, list indexing & comprehensions, default/keyword arguments, scope, `math`, `random`, and `datetime`.
- **Scripts:** `day8.py` – `day14.py`, `day12b.py`, `assignment2.py.py`

### [Week 03 — Integrated Project & Review](week%2003/README.md)
Full personal health & fitness report combining BMI, weekly step summaries, calories burned, fasting protocols, and grade analysis.
- **Scripts:** `day15Project.py`, `assignment3.py`

### Week 04 — File I/O, Errors, JSON & CSV
| Folder | Highlights |
| :--- | :--- |
| [`day 16`](week%2004/day%2016/) | Reading, writing, appending, and parsing text logs + poultry pen summary |
| [`day 17`](week%2004/day%2017/) | `try` / `except` / `else` / `finally` and custom validation errors |
| [`day 18`](week%2004/day%2018/) | `json.dumps()`, `json.loads()`, nested payloads, and `JSONDecodeError` |
| [`day 19`](week%2004/day%2019/) | `csv.reader`, `csv.DictReader`, `csv.writer`, and `csv.DictWriter` |
| [`crop_harvest`](week%2004/crop_harvest/) | Field crop harvest vs. target CSV report |
| [`week4gate`](week%2004/week4gate/) | Nested dictionary access, `.get()` defaults, and filtering |
| [`week4project`](week%2004/week4project/) | Student Score Tracker with error-tolerant CSV parsing & JSON export |
| [`week4assignments`](week%2004/week4assignments/) | Placeholder file |

### Week 05 — APIs, Auth & Data Pipelines
| Folder | Highlights |
| :--- | :--- |
| [`day 21`](week%2005/day%2021/) | REST API requests with `requests.get()` and response parsing |
| [`day 22`](week%2005/day%2022/) | Nested API data, pagination, flattening, X engagement & market prices |
| [`day 23`](week%2005/day%2023/) | `.env` API keys, bearer headers, status handling, M-Pesa & Facebook demos |
| [`day 24`](week%2005/day%2024/) | Fetch → process → report pipeline + Githunguri Dairy report |
| [`myfacebook`](week%2005/myfacebook/) | Facebook Graph API page data parser |
| [`week5exercise`](week%2005/week5exercise/) | `urllib.request`, steel supplier quotes, crop valuation & workout summary |
| [`week5gate`](week%2005/week5gate/) | Nested dict extraction (social, steel costing, taxi trips) |
| [`week5project`](week%2005/week5project/) | SMP Command Centre Dashboard with multi-endpoint aggregation & JSON export |
| [`data-dashboard-`](week%2005/data-dashboard-/) | *Submodule* — standalone API dashboard repository |

### Week 06 — pandas & NumPy
| Folder | Highlights |
| :--- | :--- |
| [`day 26`](week%2006/day%2026/) | DataFrames, indexing (`iloc`), `describe()`, and egg production log |
| [`day 27`](week%2006/day%2027/) | Boolean filtering, `.isin()`, `.apply()`, sorting & goat feeding list |
| [`day 28`](week%2006/day%2028/) | `.groupby()`, `.agg()`, `value_counts()`, `NaN` handling & Jua Kali revenue |
| [`day 29`](week%2006/day%2029/) | NumPy arrays, vectorization, masking, normalization & maize yield analysis |
| [`week6assignment`](week%2006/week6assignment/) | Mixed pandas/NumPy exercises, tiling contractor & dairy herd stats |
| [`week6gates`](week%2006/week6gates/) | Tiling contractor box & revenue totals |
| [`week6project`](week%2006/week6project/) | 28-Day SMP Fitness Analysis Report (weekly & protocol breakdowns) |
| [`data-analysis`](week%2006/data-analysis/) | *Submodule* — standalone data analysis report repository |

### Week 07 — Machine Learning & AI Coaching
| Folder | Highlights |
| :--- | :--- |
| [`day 31`](week%2007/day%2031/) | `LinearRegression` and `RandomForestClassifier` basics |
| [`day 32`](week%2007/day%2032/) | Classification reports, confusion matrices, feature importance & model comparison |
| [`day 33`](week%2007/day%2033/) | Single/batch predictions, `predict_proba()`, `joblib` & `pickle` persistence |
| [`day 34`](week%2007/day%2034/) | Simulated OpenAI chat completions, system prompts & JSON quotation assistant |
| [`openAI`](week%2007/openAI/) | Minimal fitness coach response demo |
| [`openAI_test`](week%2007/openAI_test/) | Mock OpenAI client interface test |
| [`week7assignment`](week%2007/week7assignment/) | Iris & breast cancer classifiers + delivery risk and goat health rules |
| [`week7gate`](week%2007/week7gate/) | Delivery risk efficiency classifier |
| [`week7project`](week%2007/week7project/) | SMP Performance Coach (Random Forest + coaching layer + batch report) |
| [`week7project2`](week%2007/week7project2/) | CSV-backed SMP Coach (`smp_log.csv` + `smp_coach_model.pkl` + OpenAI fallback) |

*(Saved model artifact `step_goal_model.joblib` is also stored at `week 07/`.)*

### Week 08 — JavaScript, DOM & Full-Stack Web
| Folder | Highlights |
| :--- | :--- |
| [`day 36`](week%2008/day%2036/) | JavaScript fundamentals: arrays, objects, destructuring, arrow functions |
| [`day 37`](week%2008/day%2037/) | DOM selection, text/style updates, `innerHTML`, element creation |
| [`day 38`](week%2008/day%2038/) | `async`/`await` and simulated `GET`/`POST` fetch workflows |
| [`day 39`](week%2008/day%2039/) | FastAPI check-in backend (`day39.py`) paired with JS client (`day39.js`) |
| [`AmerixHealthApp`](week%2008/AmerixHealthApp/) | Single-file Amerix Health Advisor web app |
| [`dairy`](week%2008/dairy/) | Single-file Dairy Farm Management System web app |
| [`dairyfarmdata`](week%2008/dairyfarmdata/) | Async simulated milk-records viewer |
| [`juakaliorder`](week%2008/juakaliorder/) | Juakali Order Board backed by `localStorage` |
| [`juakaliorderform`](week%2008/juakaliorderform/) | Order submission form writing to `localStorage` |
| [`juakaliWorkshop`](week%2008/juakaliWorkshop/) | Kamau Metalworks revenue & unpaid-job summary |
| [`main`](week%2008/main/) | FastAPI check-in API using Pydantic `model_dump()` |
| [`mpesastkpush`](week%2008/mpesastkpush/) | M-Pesa STK Push JSON payload & response parser |
| [`smpactivitylog`](week%2008/smpactivitylog/) | Interactive DOM activity logger with Enter-key support & counter |
| [`amerix-health-app`](week%2008/amerix-health-app/) | *Submodule* — modularized Amerix Health Advisor app |
| [`smp-tracker`](week%2008/smp-tracker/) | *Submodule* — standalone SMP tracker repository |

### Week 09 — Git & GitHub Automation
| Folder | Highlights |
| :--- | :--- |
| [`day 41`](week%2009/day%2041/) | Automating `git config`, `git init`, `.gitignore` creation & staging |
| [`day 42`](week%2009/day%2042/) | Repository verification before safe file staging |
| [`day 43`](week%2009/day%2043/) | End-to-end Git branching workflow demo in a temporary repo |
| [`day 44`](week%2009/day%2044/) | Cross-platform GitHub SSH key setup & connection test |
| [`week9gate`](week%2009/week9gate/) | Numbered commit message formatter |

### Week 10 — Portfolio & Freelance Tooling
| Folder | Highlights |
| :--- | :--- |
| [`day 46`](week%2010/day%2046/) | Developer portfolio summary generator across 4 projects |
| [`day 50`](week%2010/day%2050/) | AI Masterclass 10-week graduation & skills summary |
| [`outreachfeedback`](week%2010/outreachfeedback/) | Outreach tracker with channel counts, reply rate & follow-ups |
| [`pricing`](week%2010/pricing/) | Project quote calculator with complexity & 20% revision buffer |
| [`serviceoffer`](week%2010/serviceoffer/) | Structured freelance service offers & one-line pitch generator |
| [`week10assignments`](week%2010/week10assignments/) | Service offer, pricing tiers, proposal template & 12-month growth plan |

---

## Tech Stack

| Category | Tools & Libraries |
| :--- | :--- |
| **Languages** | Python, JavaScript (ES6+), HTML5, CSS3 |
| **Data & Analytics** | `pandas`, `numpy`, `csv`, `json` |
| **Machine Learning & AI** | `scikit-learn`, `joblib`, `pickle`, OpenAI Chat Completions API (simulated & live) |
| **Backend & APIs** | `FastAPI`, `Pydantic`, `uvicorn`, `requests`, `urllib`, `python-dotenv` |
| **Frontend** | Vanilla DOM API, `fetch` / `async`–`await`, `localStorage` |
| **Tooling** | Git, GitHub Submodules, SSH auth, VS Code |

---

## Project Structure

```text
AI-Masterclass-I/
├── .env.example
├── .gitignore
├── .gitmodules
├── README.md
├── week 01/                       # Python fundamentals (flat)
│   ├── day1.py … day7.py
│   └── README.md
├── week 02/                       # Dicts, comprehensions, functions & modules (flat)
│   ├── day8.py … day14.py, day12b.py, assignment2.py.py
│   └── README.md
├── week 03/                       # Integrated project & review (flat)
│   ├── day15Project.py, assignment3.py
│   └── README.md
├── week 04/                       # File I/O, errors, JSON & CSV
│   ├── day 16/ … day 19/
│   ├── crop_harvest/, week4assignments/, week4gate/, week4project/
│   └── (each folder has its code + README.md)
├── week 05/                       # APIs, auth & data pipelines
│   ├── day 21/ … day 24/
│   ├── myfacebook/, week5exercise/, week5gate/, week5project/
│   ├── data-dashboard-/           # Submodule
│   └── .env, .gitignore
├── week 06/                       # pandas & NumPy
│   ├── day 26/ … day 29/
│   ├── week6assignment/, week6gates/, week6project/
│   └── data-analysis/             # Submodule
├── week 07/                       # Machine learning & AI coaching
│   ├── day 31/ … day 34/
│   ├── openAI/, openAI_test/, week7assignment/, week7gate/
│   ├── week7project/, week7project2/ (includes smp_log.csv & smp_coach_model.pkl)
│   └── step_goal_model.joblib
├── week 08/                       # JavaScript, DOM & full-stack web
│   ├── day 36/ … day 39/
│   ├── AmerixHealthApp/, dairy/, dairyfarmdata/
│   ├── juakaliorder/, juakaliorderform/, juakaliWorkshop/
│   ├── main/, mpesastkpush/, smpactivitylog/
│   ├── amerix-health-app/         # Submodule
│   └── smp-tracker/               # Submodule
├── week 09/                       # Git & GitHub automation
│   ├── day 41/ … day 44/
│   └── week9gate/
└── week 10/                       # Portfolio & freelance tooling
    ├── day 46/, day 50/
    └── outreachfeedback/, pricing/, serviceoffer/, week10assignments/
```

---

## Quick Start

### 1. Clone (with submodules)
```bash
git clone --recurse-submodules https://github.com/branhamsimiyu8289/AI-Masterclass-I.git
cd AI-Masterclass-I
```

If you already cloned without `--recurse-submodules`:
```bash
git submodule update --init --recursive
```

### 2. Configure Environment Variables (optional)
For scripts that call external APIs (such as `week 05/day 23` and `week 07/week7project2`), copy `.env.example` to `.env` and fill in your own keys:
```bash
cp .env.example .env
```
> `.env` files are gitignored — never commit real API keys or secrets.

### 3. Run Scripts
```bash
# Python scripts (e.g. Week 01, Week 04–10)
python "week 01/day1.py"
python "week 10/day 50/day50.py"

# Packages needed for Weeks 05–08
pip install requests python-dotenv pandas numpy scikit-learn joblib openai fastapi uvicorn

# FastAPI backend (Week 08)
cd "week 08/main"
uvicorn main:app --reload

# JavaScript exercises (Week 08)
node "week 08/day 36/day36.js"
```
HTML apps (e.g., `week 08/AmerixHealthApp/AmerixHealthApp.html`, `week 08/smpactivitylog/smpactivitylog.html`) can be opened directly in any modern browser.

---

## Author

**Branham Simiyu**
- GitHub: [@branhamsimiyu8289](https://github.com/branhamsimiyu8289)
- Program: AI Masterclass I — 10 Weeks (Python → Data → ML → Full-Stack → Portfolio)
