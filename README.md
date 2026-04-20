# Gadgets Repair - Flask Web App

A gadget repair booking/info site built with Flask and SQLite.

## Deploy to Render (Free & Recommended)

1. **Create a GitHub account** at github.com (if you don't have one)
2. **Create a new repository** on GitHub called `gadgets-repair`
3. **Upload all these files** to your GitHub repo (drag and drop in the browser)
4. **Go to [render.com](https://render.com)** and sign up (free)
5. Click **New → Web Service**
6. Connect your GitHub repo
7. Fill in:
   - **Name:** gadgets-repair
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
8. Click **Deploy** — your site will be live at `https://gadgets-repair.onrender.com`

## Run Locally

```bash
pip install flask werkzeug gunicorn
python app.py
```

Then open http://localhost:5000

## What Was Fixed

- ✅ Passwords are now securely hashed (not stored in plain text)
- ✅ Database table is auto-created on first run
- ✅ Error messages shown in the browser instead of plain text
- ✅ Debug mode disabled for production
- ✅ Missing signup.html and login.html pages added
- ✅ requirements.txt and Procfile added for deployment
