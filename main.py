import os
from fastapi import FastAPI, HTTPException, Header, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

from services.data_fetcher import fetch_data
from services.ai_analyzer import analyze_data
from utils.rate_limiter import check_rate_limit

import logging

# Initialize app
app = FastAPI()

# Setup templates
templates = Jinja2Templates(directory="templates")

# API Key
API_KEY = "12345"

# Allowed sectors
VALID_SECTORS = [
    "technology",
    "agriculture",
    "pharmaceuticals",
    "finance",
    "energy",
    "automobile",
    "banking"
]

# Logging
logging.basicConfig(level=logging.INFO)


# ✅ UI Route
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# ✅ API Endpoint
@app.get("/analyze/{sector}")
async def analyze_sector(
    sector: str,
    request: Request,
    x_api_key: str = Header(None)
):
    try:
        # 🔐 Authentication
        if x_api_key != API_KEY:
            raise HTTPException(status_code=401, detail="Unauthorized")

        # 🚫 Rate limiting
        ip = request.client.host
        if not check_rate_limit(ip):
            raise HTTPException(status_code=429, detail="Too many requests")

        # 🔥 Normalize input
        sector = sector.lower().strip()

        # 🔥 Proper validation (THIS WAS MISSING)
        if sector not in VALID_SECTORS:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid sector. Allowed: {', '.join(VALID_SECTORS)}"
            )

        logging.info(f"Request for sector: {sector}")

        # Fetch and analyze
        data = fetch_data(sector)
        report = analyze_data(sector, data)

        return {
            "sector": sector,
            "analysis": report
        }

    except HTTPException:
        # Let FastAPI handle known errors
        raise

    except Exception as e:
        logging.error(f"Unexpected Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal Server Error")