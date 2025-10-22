# 🚀 LocalBiz Connect Pro

An intelligent lead generation tool that finds local businesses, analyzes their digital presence, and generates personalized outreach emails.

## Features

- 🔍 **Smart Business Discovery** - Find local businesses using Google Places API
- 🧠 **Website Health Analysis** - Detect outdated/missing websites automatically
- 📧 **AI Email Generation** - Create personalized outreach emails based on digital presence
- 📊 **Modern Dashboard** - Beautiful UI to filter, view, and manage leads

## Tech Stack

**Backend:**
- Python 3.8+
- Flask (REST API)
- SQLite (Database)
- Google Places API
- BeautifulSoup4 (Web scraping)

**Frontend:**
- HTML5/CSS3/JavaScript
- Modern responsive design

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Keys

Create a `.env` file in the project root:

```
GOOGLE_MAPS_API_KEY=your_api_key_here
```

Get your API key from: https://console.cloud.google.com/apis/credentials

### 3. Run the Application

```bash
python app.py
```

The app will run on `http://localhost:5000`

## Usage

1. Open the dashboard at `http://localhost:5000`
2. Enter a location - type freely or use autocomplete suggestions (e.g., "Taunton, UK")
3. Select business types (restaurants, plumbers, etc.)
4. Click "Search & Analyze"
5. View results with health scores and email drafts
6. Filter by status (No Website, Outdated, Modern)

## Website Health Scoring

The system analyzes websites based on:

- ✅ SSL/HTTPS presence
- 📱 Mobile responsiveness
- 🧮 Modern HTML/CSS practices
- 📅 Last modification date
- 🔗 Broken links detection
- ⚡ Page load speed

**Score Ranges:**
- 80-100: Modern
- 50-79: Slightly Outdated
- 0-49: Outdated

## Project Structure

```
job-finder/
├── app.py                 # Main Flask application
├── database.py            # Database models & operations
├── places_api.py          # Google Places integration
├── website_checker.py     # Website health analysis
├── email_generator.py     # Email template engine
├── static/
│   ├── styles.css        # Frontend styles
│   └── app.js            # Frontend logic
├── templates/
│   └── index.html        # Main dashboard
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## API Endpoints

- `GET /` - Main dashboard
- `POST /api/search` - Search businesses by location
- `GET /api/businesses` - Get all stored businesses
- `POST /api/analyze/<business_id>` - Analyze website health
- `GET /api/email/<business_id>` - Generate email draft

## Author

**Ilya Movshin**
Student passionate about IT and helping local businesses grow online.

## License

MIT License

