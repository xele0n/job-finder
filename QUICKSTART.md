# 🚀 Quick Start Guide

Get **LocalBiz Connect Pro** running in 5 minutes!

## Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

## Step 2: Get Google Maps API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project (or use existing)
3. Enable these APIs:
   - ✅ **Places API** (required for business search & autocomplete)
   - ✅ **Geocoding API** (required for location conversion)
   - ✅ **Maps JavaScript API** (required for autocomplete UI)
4. Create credentials → API Key
5. Copy your API key

💡 **Important:** All three APIs must be enabled for full functionality!

## Step 3: Configure Environment

Run the setup wizard:

```bash
python setup.py
```

Or manually create `.env` file:

```bash
cp .env.example .env
```

Then edit `.env` and add your API key:

```
GOOGLE_MAPS_API_KEY=your_actual_api_key_here
```

## Step 4: Run the App

```bash
python app.py
```

## Step 5: Open Dashboard

Visit: **http://localhost:5000**

---

## 🎯 Quick Usage

1. **Enter a location** 
   - Type any city name in the location field (e.g., "Taunton, UK", "London", "Manchester")
   - 🎯 **Optional:** Check "Enable suggestions" for autocomplete
   - Without autocomplete: Type freely and press Enter
   - With autocomplete: Select from dropdown suggestions for perfect formatting
2. **Select business types** (restaurants, plumbers, dentists, etc.)
3. **Click "Search & Analyze"**
4. **Wait** while the app:
   - Finds businesses via Google Places
   - Analyzes their websites for outdatedness
   - Generates personalized outreach emails
5. **Filter results** by website status
6. **Click "Generate Email"** to see personalized outreach drafts

---

## 📧 Email Features

The app automatically customizes emails based on:

- **No Website** → Offer website creation
- **Outdated** → Offer modernization (SSL, mobile, speed)
- **Slightly Outdated** → Offer enhancements
- **Inaccessible** → Offer diagnostic help
- **Modern** → General IT services intro

---

## 🧪 Example Search

**Location:** `Taunton, UK`  
**Types:** ☑️ Restaurants, ☑️ Cafes, ☑️ Plumbers

**Expected Results:**
- 10-30 local businesses
- Website health scores (0-100)
- Detected issues (No SSL, Not mobile-friendly, etc.)
- Ready-to-send emails

---

## ⚠️ Troubleshooting

### "GOOGLE_MAPS_API_KEY not found"
- Make sure `.env` file exists
- Check that API key is correctly pasted
- No spaces or quotes around the key

### Location autocomplete shows exclamation mark or doesn't work
- **Most common fix:** Enable **Maps JavaScript API** in Google Cloud Console
- Check browser console for errors (F12)
- Ensure all 3 APIs are enabled:
  - ✅ Places API
  - ✅ Geocoding API
  - ✅ Maps JavaScript API (often forgotten!)
- See **TROUBLESHOOTING_API.md** for detailed troubleshooting guide
- **Workaround:** Leave "Enable suggestions" unchecked and type location manually

### "No businesses found"
- Try a more common location (city name)
- Select "All Types" checkbox
- Check your API key has Places API enabled
- Use autocomplete suggestions for better results

### Website analysis is slow
- Normal! Each website is checked in detail
- Uncheck "Automatically analyze" for faster initial search
- Then click "Analyze" on specific businesses

---

## 🎓 Tips for Best Results

1. **Start broad** → Use "All Types" for initial search
2. **Filter aggressively** → Focus on "No Website" and "Outdated"
3. **Personalize emails** → Add custom notes about the business
4. **Track responses** → Note which emails get replies
5. **Be respectful** → Don't spam; send thoughtful, helpful emails

---

## 💡 Next Steps

- Customize email templates in `email_generator.py`
- Add more business types in `places_api.py`
- Enhance website checks in `website_checker.py`
- Export leads to CSV for CRM integration

---

**Happy Lead Hunting! 🎯**

