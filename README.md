# 🎯 Lead Scoring Tool

A minimal AI-powered lead scoring web app built for the Tophawks AI Internship assignment.

Enter a lead's details and instantly get a **Conversion Probability Score (0–100)** with an actionable sales recommendation.

---

## 📁 Project Structure

```
lead-scorer/
├── app.py               # FastAPI backend + scoring logic
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # Frontend UI
└── static/
    ├── style.css        # Styling
    └── script.js        # Form submission logic
```

---

## 🚀 How to Run

```bash
# 1. Clone the repo
git clone https://github.com/your-username/lead-scorer.git
cd lead-scorer

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the server
uvicorn app:app --reload

# 4. Open in browser
# http://localhost:8000
```

---

## ⚙️ How Scoring Works

The scoring engine uses a **rule-based weighted system** (no ML training data needed):

| Signal | Max Points | Why |
|---|---|---|
| Industry match | 20 | SaaS/Finance convert higher |
| Company size | 20 | Enterprise = larger deal |
| Pricing page visits | 24 | Strongest intent signal |
| Demo requested | 18 | Direct purchase intent |
| Email engagement | 10 | Nurture effectiveness |
| Website visits | 8 | General interest |
| Recency | -20 to 0 | Stale leads don't close |

**Score Buckets:**
- 🔥 70–100 → Hot → Call within 24 hours  
- 🌡️ 45–69 → Warm → Send personalized email  
- 🧊 0–44 → Cold → Add to drip campaign

---

## 🛠 Tech Stack

- **Backend:** Python, FastAPI
- **Frontend:** HTML, CSS, Vanilla JS
- **Templates:** Jinja2

---

## 📬 API

`POST /score`

```json
{
  "industry": "SaaS",
  "company_size": "Mid-Market",
  "website_visits": 30,
  "pricing_page_visits": 3,
  "emails_opened": 5,
  "demo_requested": true,
  "days_since_last_contact": 2
}
```

Response:
```json
{
  "score": 87,
  "label": "Hot 🔥",
  "action": "Call within 24 hours",
  "color": "#e74c3c"
}
```
