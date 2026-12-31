# Project Quote Calculator

File: `pricing.py`

Calculates project quotes from estimated hours, target hourly rate, complexity factor, and a 20% revision buffer rounded to the nearest `$50`.

## Sample Output
```text
Project: Automated weekly CSV report
  Base cost:       $280  (8h x $35/h)
  With 20% buffer: $336
  Quote price:     $350  (rounded to nearest $50)

Project: FastAPI + Supabase integration
  Quote price:     $1,250  (rounded to nearest $50)

Project: Full SMP tracker tool with dashboard
  Quote price:     $4,050  (rounded to nearest $50)
```
