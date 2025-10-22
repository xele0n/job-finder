# 🔧 Google Maps API Troubleshooting

If you see an **exclamation mark** (⚠️) or error when trying to use autocomplete, follow this guide.

---

## 🎯 Common Issues & Solutions

### Issue 1: "This page can't load Google Maps correctly"

**Cause:** API key is missing or invalid

**Solution:**
1. Check your `.env` file exists in project root
2. Verify your API key is correct (no extra spaces)
3. Make sure it looks like: `GOOGLE_MAPS_API_KEY=AIzaSyB...`

---

### Issue 2: Exclamation mark in autocomplete dropdown

**Cause:** Maps JavaScript API is not enabled

**Fix this NOW:**

1. **Go to:** [Google Cloud Console](https://console.cloud.google.com/apis/library)

2. **Search for and enable these 3 APIs:**
   - ✅ **Places API** (for business search)
   - ✅ **Geocoding API** (for location conversion)
   - ✅ **Maps JavaScript API** (for autocomplete UI) ← **Most commonly forgotten!**

3. **How to enable:**
   - Click on each API name
   - Click the blue "Enable" button
   - Wait 30 seconds for it to activate

4. **Refresh your browser** and try again

---

### Issue 3: "This API project is not authorized to use this API"

**Cause:** API restrictions blocking your domain

**Solution:**
1. Go to [API Credentials](https://console.cloud.google.com/apis/credentials)
2. Click on your API key
3. Under "API restrictions":
   - Select "Don't restrict key" (for testing)
   - OR add these specific APIs:
     * Places API
     * Geocoding API
     * Maps JavaScript API
4. Under "Application restrictions":
   - Select "None" (for local testing)
   - OR add `http://localhost:5000` to allowed referrers
5. Click "Save"
6. Wait 5 minutes for changes to take effect

---

### Issue 4: "You must enable Billing on the Google Cloud Project"

**Cause:** No billing account attached

**Solution:**
1. Go to [Billing](https://console.cloud.google.com/billing)
2. Link a billing account (you get $200 free credit!)
3. Google provides **$200/month free tier** which is enough for thousands of searches

**Don't worry about costs:**
- First $200/month is FREE
- LocalBiz Connect Pro uses minimal API calls
- You likely won't be charged unless you do massive searches

---

### Issue 5: Console shows "initAutocomplete is not defined"

**Cause:** JavaScript loading timing issue

**Solution:**
1. Hard refresh the page: `Ctrl+Shift+R` (Windows/Linux) or `Cmd+Shift+R` (Mac)
2. Clear browser cache
3. Check browser console for other errors

---

## 🔍 How to Check What's Wrong

### Step 1: Open Browser Console
- **Chrome/Edge:** Press `F12` or `Ctrl+Shift+J`
- **Firefox:** Press `F12` or `Ctrl+Shift+K`
- **Safari:** Enable Dev Tools, then `Cmd+Option+C`

### Step 2: Look for Error Messages
Common errors you might see:

```
❌ Google Maps authentication failed
   → Your API key is invalid or restricted

❌ Maps JavaScript API is not enabled
   → Enable it in Google Cloud Console

❌ RefererNotAllowedMapError
   → Add localhost to allowed referrers

❌ ApiProjectNotAuthorized
   → Enable the required APIs
```

### Step 3: Test Your API Key

Run this in your browser console when on the page:
```javascript
console.log('API Key loaded:', typeof google !== 'undefined');
```

If it says `false`, the API didn't load.

---

## ✅ Verification Checklist

Use this checklist to ensure everything is set up correctly:

- [ ] `.env` file exists in project root
- [ ] `GOOGLE_MAPS_API_KEY` is set in `.env`
- [ ] API key has no spaces or quotes
- [ ] **Places API** is enabled in Google Cloud
- [ ] **Geocoding API** is enabled in Google Cloud
- [ ] **Maps JavaScript API** is enabled in Google Cloud ← **Critical!**
- [ ] Billing is enabled (even with free tier)
- [ ] API restrictions allow localhost (or are unrestricted for testing)
- [ ] Waited 5 minutes after making changes
- [ ] Browser cache cleared
- [ ] Page refreshed

---

## 🚀 Quick Setup (Start Fresh)

If nothing works, start from scratch:

### 1. Create New API Key
```bash
# Go to: https://console.cloud.google.com/apis/credentials
# Click "Create Credentials" → "API Key"
# Copy the new key
```

### 2. Enable All Required APIs
```bash
# Go to: https://console.cloud.google.com/apis/library
# Search and enable each:
- Places API
- Geocoding API  
- Maps JavaScript API
```

### 3. Set Up Billing
```bash
# Go to: https://console.cloud.google.com/billing
# Link billing account (get $200 free credit)
```

### 4. Update Your .env File
```bash
GOOGLE_MAPS_API_KEY=your_new_api_key_here
```

### 5. Restart Application
```bash
# Stop the app (Ctrl+C)
# Start it again
python app.py
```

### 6. Test
- Open http://localhost:5000
- Check "Enable suggestions" checkbox
- Start typing in location field
- Should see suggestions appear!

---

## 💡 Pro Tips

### Tip 1: Use Without Autocomplete
If autocomplete isn't working, **you can still use the app**:
- Leave "Enable suggestions" unchecked
- Type location manually: "London, UK"
- App will work perfectly fine!

### Tip 2: Check API Usage
Monitor your usage:
- Go to [APIs Dashboard](https://console.cloud.google.com/apis/dashboard)
- See how many requests you've made
- Stay within free tier limits

### Tip 3: Multiple API Keys
For production, create separate keys:
- Development key (unrestricted)
- Production key (restricted to your domain)

---

## 📞 Still Not Working?

### Check These Resources:

1. **Google Maps Platform Status**
   - https://status.cloud.google.com/
   - Check if services are down

2. **Google Cloud Console Logs**
   - https://console.cloud.google.com/logs
   - See detailed error messages

3. **Browser Console**
   - Press F12
   - Check for JavaScript errors
   - Look in Network tab for failed requests

4. **Test Connection Script**
   ```bash
   python test_connection.py
   ```
   This will test your API setup

---

## 🎓 Understanding Google Maps Pricing

**Free Tier (Monthly):**
- First $200 of usage FREE
- Equals approximately:
  - 28,000 place searches
  - 40,000 autocomplete requests
  - Way more than you'll use for lead generation!

**LocalBiz Connect Pro Usage:**
- Each search: ~1-5 API calls
- Each autocomplete: ~1 call per few characters
- Average user: <$10/month worth of calls
- **Your $200 credit covers this easily**

---

## ✅ Success Indicators

You'll know it's working when:
- ✅ No error messages in browser console
- ✅ Checkbox "Enable suggestions" is clickable
- ✅ Typing shows dropdown with city suggestions
- ✅ Selecting suggestion fills input
- ✅ Search finds businesses successfully

---

## 📧 Error Messages Explained

| Error | Meaning | Fix |
|-------|---------|-----|
| `gm_authFailure` | API key invalid | Check API key in .env |
| `RefererNotAllowed` | Domain not allowed | Add localhost to referrers |
| `ApiNotActivated` | API not enabled | Enable API in console |
| `OVER_QUERY_LIMIT` | Too many requests | Wait or upgrade plan |
| `REQUEST_DENIED` | Missing billing | Enable billing account |

---

**Bottom Line:** Most issues are solved by enabling **Maps JavaScript API** in Google Cloud Console! 🎯

