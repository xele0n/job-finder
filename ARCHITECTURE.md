# 🏗️ Architecture Overview

## System Design

**LocalBiz Connect Pro** is a full-stack web application designed to help you find local businesses, analyze their digital presence, and generate personalized outreach emails.

---

## 🧩 Component Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     FRONTEND (Browser)                      │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐ │
│  │   HTML/CSS   │  │  JavaScript  │  │  Dashboard UI    │ │
│  │  (templates) │  │   (app.js)   │  │  (index.html)    │ │
│  └──────┬───────┘  └──────┬───────┘  └────────┬─────────┘ │
└─────────┼──────────────────┼────────────────────┼───────────┘
          │                  │                    │
          └──────────────────┴────────────────────┘
                             │
                    HTTP/JSON REST API
                             │
┌─────────────────────────────┴───────────────────────────────┐
│                   BACKEND (Flask Server)                    │
│  ┌─────────────────────────────────────────────────────┐   │
│  │                      app.py                         │   │
│  │              (API Routes & Controllers)             │   │
│  └────┬─────────┬──────────┬──────────┬─────────┬──────┘   │
│       │         │          │          │         │          │
│  ┌────▼────┐ ┌─▼────────┐ ┌▼────────┐ ┌▼───────┐ ┌▼──────┐ │
│  │ Places  │ │ Website  │ │  Email  │ │Database│ │Config │ │
│  │   API   │ │ Checker  │ │Generator│ │ Module │ │Manager│ │
│  └────┬────┘ └─────┬────┘ └─────────┘ └───┬────┘ └───────┘ │
└───────┼────────────┼──────────────────────┼─────────────────┘
        │            │                      │
        │            │                  ┌───▼─────┐
        │            │                  │ SQLite  │
        │            │                  │Database │
        │            │                  └─────────┘
        │            │
┌───────▼────────┐   │
│ Google Places  │   │
│      API       │   │
└────────────────┘   │
                     │
            ┌────────▼────────┐
            │ Target Websites │
            │  (HTTP Checks)  │
            └─────────────────┘
```

---

## 📁 File Structure

```
job-finder/
│
├── 📄 app.py                    # Main Flask application & API routes
├── 📄 config.py                 # Configuration management
├── 📄 database.py               # SQLite database operations
├── 📄 places_api.py             # Google Places API integration
├── 📄 website_checker.py        # Website health analysis logic
├── 📄 email_generator.py        # Email template engine
│
├── 📄 setup.py                  # Setup wizard for first-time users
├── 📄 test_connection.py        # Connection & dependency tests
│
├── 📄 requirements.txt          # Python dependencies
├── 📄 README.md                 # Main documentation
├── 📄 QUICKSTART.md             # Quick start guide
├── 📄 ARCHITECTURE.md           # This file
│
├── 📁 templates/
│   └── index.html               # Main dashboard HTML
│
├── 📁 static/
│   ├── styles.css               # Frontend styles
│   └── app.js                   # Frontend JavaScript
│
├── .env                         # Environment variables (not in git)
└── .gitignore                   # Git ignore rules
```

---

## 🔄 Data Flow

### 1️⃣ **Business Search Flow**

```
User Input (Location + Types)
    ↓
Frontend (app.js) → POST /api/search
    ↓
Flask Route Handler (app.py)
    ↓
Places API Module (places_api.py)
    ↓
Google Places API (External)
    ↓
Business Data Returns
    ↓
Database Storage (database.py)
    ↓
Auto Website Analysis (if enabled)
    ↓
Website Checker (website_checker.py)
    ↓
HTTP Requests to Target Websites
    ↓
Analysis Results Stored
    ↓
JSON Response to Frontend
    ↓
Display in Dashboard
```

### 2️⃣ **Website Analysis Flow**

```
Business Website URL
    ↓
Website Checker Module
    ↓
┌──────────────────────────────┐
│  Parallel Checks:            │
│  • SSL/HTTPS Detection       │
│  • Mobile Viewport Check     │
│  • HTML Quality Analysis     │
│  • Last-Modified Header      │
│  • Page Load Speed           │
│  • Meta Tags Validation      │
│  • Broken Links Check        │
│  • CMS Version Detection     │
└──────────────────────────────┘
    ↓
Score Calculation (0-100)
    ↓
Status Determination:
  • 80-100: Modern
  • 50-79:  Slightly Outdated
  • 0-49:   Outdated
    ↓
Flags List (issues found)
    ↓
Store in Database
```

### 3️⃣ **Email Generation Flow**

```
Business Data + Website Status
    ↓
Email Generator Module
    ↓
Template Selection Logic:
  • No Website     → Website Creation Offer
  • Outdated       → Modernization Offer
  • Slightly Old   → Enhancement Suggestions
  • Inaccessible   → Diagnostic Help Offer
  • Modern         → General Services Intro
    ↓
Dynamic Content Injection
    ↓
Personalized Email Generated
    ↓
Display in Modal
```

---

## 🗄️ Database Schema

```sql
CREATE TABLE businesses (
    -- Identity
    id                  INTEGER PRIMARY KEY,
    place_id            TEXT UNIQUE,           -- Google Places ID
    
    -- Basic Info
    name                TEXT NOT NULL,
    address             TEXT,
    location            TEXT,                  -- Search location
    business_type       TEXT,
    website             TEXT,
    phone               TEXT,
    
    -- Google Data
    rating              REAL,
    user_ratings_total  INTEGER,
    business_status     TEXT,
    
    -- Website Analysis
    website_status      TEXT,                  -- 'No Website', 'Modern', etc.
    health_score        INTEGER,               -- 0-100
    flags               TEXT,                  -- JSON array of issues
    
    -- Metadata
    analyzed_at         TEXT,
    created_at          TEXT DEFAULT CURRENT_TIMESTAMP,
    updated_at          TEXT DEFAULT CURRENT_TIMESTAMP
);
```

---

## 🔌 API Endpoints

### Search & Discovery

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/search` | Search businesses by location |
| GET | `/api/businesses` | Get all businesses (with filters) |
| GET | `/api/business/<id>` | Get single business details |
| GET | `/api/business-types` | Get available business types |

### Analysis

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/analyze/<id>` | Analyze/re-analyze website |
| POST | `/api/bulk-analyze` | Analyze multiple businesses |
| GET | `/api/statistics` | Get overall statistics |

### Email Generation

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/email/<id>` | Generate email for business |
| GET | `/api/email/<id>/preview` | Get HTML email preview |

---

## 🧠 Website Health Scoring

### Scoring Algorithm

```python
Initial Score: 100

Deductions:
  - No SSL (HTTP only):        -25 points
  - No mobile viewport:        -15 points
  - Not updated in 2+ years:   -15 points
  - Very slow load (>5s):      -15 points
  - Slow load (>3s):           -8 points
  - Old CMS version:           -12 points
  - Old HTML tags (<font>):    -10 points
  - Table-based layout:        -8 points
  - Excessive inline styles:   -7 points
  - Missing meta description:  -5 points
  - Missing title:             -5 points
  - 3+ broken links:           -10 points
  - 1-2 broken links:          -5 points

Final Score: max(0, min(100, score))

Status Mapping:
  80-100:  Modern
  50-79:   Slightly Outdated
  0-49:    Outdated
  Error:   Inaccessible
```

---

## 🔐 Security Considerations

### Current Implementation
- Environment variables for sensitive data
- No passwords stored
- Read-only Google Places API access
- SQLite database (local only)
- Input sanitization on frontend

### Production Recommendations
1. Use PostgreSQL instead of SQLite
2. Add authentication/authorization
3. Rate limiting on API endpoints
4. CORS restrictions
5. HTTPS only
6. API key rotation
7. Database encryption
8. Input validation on backend

---

## 🚀 Scaling Considerations

### Current Limitations
- Single-threaded Flask dev server
- Synchronous website checking
- Local SQLite database
- No caching

### Scaling Strategy
1. **Performance**
   - Use Gunicorn/uWSGI for production
   - Async website checking (asyncio/Celery)
   - Redis for caching API results
   - CDN for static assets

2. **Database**
   - Migrate to PostgreSQL
   - Add database indexes
   - Connection pooling

3. **Infrastructure**
   - Deploy on cloud (AWS/GCP/Heroku)
   - Load balancer for multiple instances
   - Background job queue for analysis

---

## 🧪 Testing Strategy

### Unit Tests
- Database operations
- Email template generation
- Website scoring logic
- API helper functions

### Integration Tests
- API endpoints
- Google Places integration
- Website checker with mock sites

### Manual Tests
- Use `test_connection.py` for setup validation
- Test with various locations
- Test different business types
- Verify email quality

---

## 🔧 Configuration Options

Edit `.env` file:

```bash
# Required
GOOGLE_MAPS_API_KEY=your_key_here

# Optional
YOUR_NAME=Your Name
YOUR_TITLE=Your Professional Title
DEFAULT_SEARCH_RADIUS=5000
MAX_RESULTS_PER_TYPE=15
REQUEST_TIMEOUT=10
DATABASE_PATH=localbiz.db
FLASK_ENV=development
FLASK_DEBUG=1
```

---

## 🐛 Debugging

### Enable Debug Mode
Set in `.env`:
```
FLASK_DEBUG=1
```

### Check Logs
- Flask prints to console
- Database errors logged
- API errors returned as JSON

### Common Issues
1. **API Key Error** → Check `.env` file
2. **No Results** → Verify API key has Places API enabled
3. **Slow Analysis** → Normal for many businesses
4. **Import Errors** → Run `pip install -r requirements.txt`

---

## 📈 Future Enhancements

### Planned Features
- [ ] Export leads to CSV/Excel
- [ ] CRM integration (Salesforce, HubSpot)
- [ ] Email tracking (opens/clicks)
- [ ] Automated follow-up scheduler
- [ ] Advanced filtering (by rating, price, etc.)
- [ ] Custom email templates
- [ ] A/B testing for emails
- [ ] Analytics dashboard
- [ ] Mobile app version

### Technical Improvements
- [ ] TypeScript frontend
- [ ] React/Vue framework
- [ ] API documentation (Swagger)
- [ ] Docker containerization
- [ ] CI/CD pipeline
- [ ] Automated testing suite
- [ ] Performance monitoring

---

## 📚 Additional Resources

- [Google Places API Docs](https://developers.google.com/maps/documentation/places/web-service)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [BeautifulSoup Docs](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)

---

**Built with ❤️ by Ilya Movshin**

