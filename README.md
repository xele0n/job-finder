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


Get your API key from: https://console.cloud.google.com/apis/credentials

**Important:** Enable these 3 APIs in Google Cloud Console:
- Places API
- Geocoding API  
- Maps JavaScript API

See `TROUBLESHOOTING_API.md` if you have issues with autocomplete.

### 3. Run the Application

```bash
python app.py
```

The app will run on `http://localhost:5000`

## Usage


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


## Author

xele0n

