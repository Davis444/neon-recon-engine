
---

# 🚀 AI Security Pipeline (Burp-Lite Passive Recon Engine)

A **passive web reconnaissance and security analysis platform** inspired by Burp Suite.

This tool uses a headless Chromium browser (Playwright) to simulate real user behavior and capture **network traffic, API endpoints, JavaScript assets, cookies, and runtime behavior** from modern JavaScript-heavy applications.

It is designed for **security research, API discovery, and frontend attack surface mapping**.

---

# 🧠 Key Features

* 🌐 Passive web reconnaissance (no active exploitation)
* 🧩 JavaScript-heavy site support (React / Next.js / SPA apps)
* 🔍 Network request + response capture (Burp-style monitoring)
* 📡 API endpoint discovery (`/api`, GraphQL, versioned routes)
* 🍪 Cookie + session extraction
* 🧠 Technology fingerprinting (React, Next.js, Vue, WordPress, etc.)
* ⚠️ Basic security header analysis
* 📊 Risk scoring engine (LOW / MEDIUM / HIGH)
* ⚡ Fast async scanning with concurrency control

---

# 🏗️ Architecture

```
Frontend (Next.js)
        ↓
FastAPI Backend
        ↓
Playwright Headless Chromium
        ↓
Live Page Execution + Network Capture
        ↓
Analysis Engine (Endpoints, Tech, Risk)
        ↓
Structured JSON Response
```

---

# 📦 Project Structure

## Frontend

Built with **Next.js + React**

* `UrlSubmissionForm` → submit target URLs
* `ResultsDisplay` → visualize scan output
* `ResultRow` → expandable scan breakdown UI

## Backend

Built with **FastAPI + Playwright**

* API layer (routes)
* Scanner engine (Playwright crawler)
* Request interceptor (network capture)
* Analysis engine (risk + tech detection)
* URL normalization utilities

---

# ⚙️ How It Works

1. User submits a URL
2. Headless Chromium loads the page
3. Page executes JavaScript (like a real browser)
4. All network traffic is intercepted
5. API calls, scripts, and endpoints are captured
6. HTML is analyzed for technologies + patterns
7. Risk score is calculated
8. Structured JSON is returned to frontend

---

# 🚀 Getting Started

## 📌 Prerequisites

* Node.js 18+
* Python 3.10+
* pip
* Playwright

---

## 🖥️ Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Runs on:

```
http://localhost:3000
```

---

## ⚙️ Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Install Playwright browsers:

```bash
playwright install
```

Start server:

```bash
uvicorn app.main:app --reload
```

Runs on:

```
http://127.0.0.1:8000
```

---

# 📡 API Endpoint

### POST `/api/scan`

Request:

```json
{
  "urls": ["https://example.com"]
}
```

Response:

```json
{
  "status": "COMPLETE",
  "results": [
    {
      "url": "https://example.com",
      "technologies": ["React", "Next.js"],
      "endpoints": ["/api/user"],
      "cookies": [],
      "requests": [],
      "risk": "MEDIUM"
    }
  ]
}
```

---

# 📊 Risk Engine

| Score Range | Level  |
| ----------- | ------ |
| 0–70        | LOW    |
| 70–150      | MEDIUM |
| 150+        | HIGH   |

Risk is calculated using:

* Number of requests
* API exposure
* GraphQL detection
* CMS fingerprinting

---

# 🔒 Security Use Cases

* Attack surface mapping
* API discovery for penetration testing
* Frontend reconnaissance (SPA apps)
* Technology stack fingerprinting
* Security header auditing

---

# 🧪 Tech Stack

### Frontend

* Next.js
* React
* TailwindCSS

### Backend

* FastAPI
* Playwright
* BeautifulSoup4
* AsyncIO

---

# ⚠️ Disclaimer

This tool is intended for:

* Educational purposes
* Authorized security testing
* Research environments

Do not use on systems without permission.

---

# 🧠 Future Improvements

* Active proxy interception mode (Burp-like MITM)
* WebSocket traffic capture
* GraphQL query parsing
* OpenAPI schema generation
* AI-powered vulnerability detection
* Replay / request modification engine

---

# 👨‍💻 Author

Built as a **security research + browser automation engine** for modern web application analysis.

---
