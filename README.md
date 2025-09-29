# Currency Converter Web App

## Overview
A sleek and responsive currency converter built with FastAPI and FreeCurrencyAPI.  
It allows users to:
- List available currencies
- Get live exchange rates
- Convert amounts between currencies

The project demonstrates strong Python, FastAPI, and async programming skills, along with clean architecture and caching.

---

## Tech Stack
- Python 3.12
- FastAPI (API backend)
- HTTPX (async HTTP requests)
- Pydantic (data validation and settings management)
- Jinja2 + Bootstrap 5 (frontend)
- FreeCurrencyAPI (currency data)
- TTLCache (in-memory caching for performance)

---

## Features
- List currencies with their name and symbol
- Get exchange rates for any currency pair
- Convert amounts between currencies
- Caching for improved performance
- Async requests for fast response times
- Clean and maintainable code with proper structure

---

## Project Structure
```
currency-converter/
│
├─ app/
│  ├─ main.py           # FastAPI entrypoint
│  ├─ api/
│  │  ├─ routes.py      # API endpoints
│  │  └─ services.py    # Business logic (API calls, cache)
│  ├─ core/
│  │  └─ config.py      # App settings
│  └─ templates/        # HTML templates (frontend)
│
├─ .env.example          # Environment variables template
├─ requirements.txt      # Python dependencies
└─ README.txt            # Project overview
```

---

## Setup & Usage
1. Create a virtual environment:
   ```
   python3 -m venv .venv
   source .venv/bin/activate   # Mac/Linux
   .venv\Scripts\activate      # Windows
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Create `.env` from `.env.example` and add your FreeCurrencyAPI key.

4. Run the app:
   ```
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

5. Open in browser: `http://localhost:8000`  
   Or use API endpoints under `/api`:
   - `/api/currencies` → list currencies  
   - `/api/rate/{base}/{target}` → get exchange rate  
   - `/api/convert` → convert amount (POST request)

---

## Key Learnings
- Async API requests with HTTPX for performance
- Data validation with Pydantic
- Clean project structure and modular design
- Basic caching implementation
- Frontend integration with FastAPI and Jinja2

---

## Notes
- Designed for **demonstration and interview purposes**
- Easy to extend with historical rates, charts, or user authentication