# AXIOM Encryption System — Flask Web App

Works on all devices (phone, tablet, desktop).

---

## Run Locally

```bash
pip install flask gunicorn
python app.py
```
Then open: http://localhost:5000

---

## Deploy FREE on Railway (recommended, easiest)

1. Go to https://railway.app and sign up (free)
2. Click **New Project** → **Deploy from GitHub repo**
3. Push this folder to a GitHub repo first (see below)
4. Railway auto-detects the Procfile and deploys
5. Click **Generate Domain** → you get a public URL instantly

### Push to GitHub first:
```bash
git init
git add .
git commit -m "AXIOM web app"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/axiom-encryptor.git
git push -u origin main
```

---

## Deploy FREE on Render

1. Go to https://render.com and sign up
2. New → **Web Service** → connect your GitHub repo
3. Set:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
4. Click **Create Web Service**
5. You get a `.onrender.com` URL — share it with anyone

---

## Files

```
axiom_web/
├── app.py              ← Flask server + cipher logic
├── requirements.txt    ← Flask + gunicorn
├── Procfile            ← tells Railway/Render how to start
└── templates/
    └── index.html      ← full web UI (mobile-friendly)
```
