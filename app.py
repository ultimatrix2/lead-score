from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import math

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class Lead(BaseModel):
    industry: str
    company_size: str
    website_visits: int
    pricing_page_visits: int
    emails_opened: int
    demo_requested: bool
    days_since_last_contact: int


def score_lead(lead: Lead) -> dict:
    score = 0

    # Industry weight
    industry_score = {
        "SaaS": 20, "Finance": 18, "Healthcare": 16,
        "Retail": 12, "Education": 10, "Other": 8
    }
    score += industry_score.get(lead.industry, 8)

    # Company size
    size_score = {"Enterprise": 20, "Mid-Market": 15, "SMB": 8, "Startup": 5}
    score += size_score.get(lead.company_size, 5)

    # Pricing page visits (strong intent signal)
    score += min(lead.pricing_page_visits * 8, 24)

    # Email engagement
    score += min(lead.emails_opened * 2, 10)

    # Website visits (diminishing returns)
    score += min(math.log1p(lead.website_visits) * 2, 8)

    # Demo requested (biggest signal)
    if lead.demo_requested:
        score += 18

    # Recency penalty
    if lead.days_since_last_contact <= 3:
        score += 0
    elif lead.days_since_last_contact <= 7:
        score -= 5
    elif lead.days_since_last_contact <= 30:
        score -= 12
    else:
        score -= 20

    score = max(0, min(100, round(score)))

    if score >= 70:
        label = "Hot "
        action = "Call within 24 hours"
        color = "#e74c3c"
    elif score >= 45:
        label = "Warm "
        action = "Send personalized follow-up email"
        color = "#f39c12"
    else:
        label = "Cold "
        action = "Add to drip campaign"
        color = "#3498db"

    return {"score": score, "label": label, "action": action, "color": color}


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/score")
def get_score(lead: Lead):
    return score_lead(lead)
