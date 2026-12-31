# Day 23 — API Keys, Auth & Rate Limits

Files: `day23.py`, `day23env.py`

Loading API keys from environment variables / `.env` with `python-dotenv`, building auth headers, handling HTTP error status codes (`401`, `403`, `429`, `500`), and simulating M-Pesa Daraja and Facebook Graph API integrations. *(Note: `day23env.py` prints `OPENAI_API_KEY` from `.env` if set—avoid committing or sharing that output.)*

## Sample Output
```text
Key loaded: smp_test...c123
Ready to make authenticated requests.
...
Status 200: OK, got {'members': [{'name': 'James Omondi'}]}
Status 401: Authentication failed. Check your API key.
Status 429: Rate limit exceeded. Wait before retrying.
Status 500: Server error (500). Try again later.
...
FACEBOOK PAGE DATA
  Page:       Amerix
  Page likes: 284,000
  Followers:  291,500
```
