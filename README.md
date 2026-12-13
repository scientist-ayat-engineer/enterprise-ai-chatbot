<div align="center">

# 💬 Nova — Enterprise AI Customer Support Chatbot

**An AI assistant that answers customer questions instantly, remembers the conversation and sounds like a trained support agent.**

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLM_API-F55036?style=for-the-badge&logo=lightning&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Vercel](https://img.shields.io/badge/Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)
![Firebase](https://img.shields.io/badge/Firebase-FFCA28?style=for-the-badge&logo=firebase&logoColor=black)

![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)
![CI](https://github.com/scientist-ayat-engineer/enterprise-ai-chatbot/actions/workflows/ci.yml/badge.svg)
![CD](https://github.com/scientist-ayat-engineer/enterprise-ai-chatbot/actions/workflows/cd.yml/badge.svg)
![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white)
![Lint](https://img.shields.io/badge/Lint-Ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)
![PRs](https://img.shields.io/badge/PRs-welcome-ff69b4?style=flat-square)
![Made with love](https://img.shields.io/badge/Made_with-❤-ef4444?style=flat-square)

[**🚀 Live Demo**](https://enterprise-ai-chatbot-six.vercel.app) · [**📂 Repository**](https://github.com/scientistayat-engineer/enterprise-ai-chatbot) · [**🐞 Report a Bug**](https://github.com/scientistayat-engineer/enterprise-ai-chatbot/issues)

</div>

---

## 📖 Table of Contents

1. [Overview](#-overview)
2. [Screenshots](#-screenshots)
3. [Features](#-features)
4. [How It Works](#-how-it-works)
5. [Tech Stack](#-tech-stack)
6. [Project Structure](#-project-structure)
7. [Installation](#-installation)
8. [Configuration](#-configuration)
9. [API Reference](#-api-reference)
10. [Error Handling](#-error-handling)
11. [Security](#-security)
12. [Testing](#-testing)
13. [Deployment](#-deployment)
14. [CI/CD Pipeline](#-cicd-pipeline)
15. [Roadmap](#-roadmap)
16. [Author](#-author)

---

## 🎯 Overview

Companies receive thousands of customer queries every day. **Nova** is an AI chatbot for the fictional fintech bank *Nexora Bank* that automatically answers questions about cards, payments, refunds and accounts, so human agents can focus on complex cases.

The project is built like a real product: a clean **FastAPI** backend, the **Groq** LLM API for fast responses, a polished neon-themed website with a full-screen chat app, secure API-key handling and automated tests.

> **Business problem:** support teams are overloaded with repetitive questions.
> **Solution:** an LLM-powered assistant that understands the question, keeps context and replies professionally, 24/7.

## 📸 Screenshots

| Landing page | Chat app (dark) | Chat app (light) |
|:---:|:---:|:---:|
| ![Landing](docs/screenshots/landing.png) | ![Chat dark](docs/screenshots/chat-dark.png) | ![Chat light](docs/screenshots/chat-light.png) |

📄 **More documentation:** [Project report (PDF)](docs/Nova-Report.pdf) · [Presentation (PDF)](docs/Nova-Presentation.pdf)

## ✨ Features

| | Feature | Description |
|---|---|---|
| 🧠 | **AI chat system** | User sends a message and the Groq LLM generates a helpful response |
| 💬 | **Conversation memory** | The last 20 messages are sent with every request, so Nova never loses context |
| 🎭 | **AI persona** | A professional system prompt defines tone, scope and safety rules |
| 🛡️ | **Error handling** | Empty messages, API errors, rate limits and missing API keys are all handled |
| 🔐 | **Secure API management** | Keys live in `.env`, never in code or Git. `.env.example` is provided |
| 🎙️ | **Voice input** | Speak your question using the browser's speech recognition |
| 🕘 | **Chat history sidebar** | Multiple conversations, saved in the browser, with delete support |
| ⚡ | **Quick-reply chips** | One-tap common questions: lost card, refunds, failed payments |
| ✍️ | **Markdown + typing effect** | Bold text and lists render nicely; replies stream in word by word |
| 🌗 | **Dark / light mode** | Neon theme that follows the system preference |
| 📱 | **Responsive design** | Works on phones, tablets and desktops |

## 🔄 How It Works

```mermaid
sequenceDiagram
    participant U as Customer (Browser)
    participant F as Frontend (HTML/CSS/JS)
    participant A as FastAPI backend
    participant G as Groq LLM API
    U->>F: Types or speaks a question
    F->>A: POST /api/chat (message history)
    A->>A: Validate input, add system prompt
    A->>G: chat.completions.create(...)
    G-->>A: Generated answer
    A-->>F: { "reply": "..." }
    F-->>U: Streams the answer with markdown
```

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python 3.11+, FastAPI, Uvicorn |
| **LLM** | Groq API (`llama-3.3-70b-versatile` by default) |
| **Config** | python-dotenv |
| **Frontend** | HTML5, CSS3, vanilla JavaScript |
| **Testing** | pytest, FastAPI TestClient |
| **CI/CD** | GitHub Actions, Ruff (lint), Dependabot |
| **Deployment** | Vercel (full app), Firebase Hosting (optional frontend) |

## 📁 Project Structure

```
enterprise-ai-chatbot/
├── app.py                  # FastAPI app: routes, validation, Groq integration
├── requirements.txt        # Runtime dependencies
├── requirements-dev.txt    # Test dependencies
├── pytest.ini              # pytest configuration
├── ruff.toml               # Lint rules
├── .github/
│   ├── workflows/ci.yml    # Lint + tests + frontend + secrets check
│   ├── workflows/cd.yml    # Deploy to Vercel (and optional Firebase)
│   └── dependabot.yml      # Weekly dependency updates
├── .env.example            # Environment variable template (safe to commit)
├── .gitignore              # Keeps .env and caches out of Git
├── vercel.json             # Vercel deployment config
├── firebase.json           # Firebase Hosting config (optional)
├── LICENSE
├── README.md
├── templates/
│   └── index.html          # Website + chat app markup
├── static/
│   ├── style.css           # Neon design system, dark/light themes
│   └── script.js           # Chat logic, history, voice input, API calls
├── scripts/
│   └── build_firebase.py   # Prepares the frontend for Firebase Hosting
├── tests/
│   └── test_api.py         # API tests
└── docs/
    ├── Nova-Report.docx / .pdf         # Project report
    ├── Nova-Presentation.pptx / .pdf   # Slide deck
    └── screenshots/                    # README screenshots
```

## ⚙️ Installation

**Prerequisites:** Python 3.11+, Git, and a free [Groq API key](https://console.groq.com/keys).

```bash
# 1. Clone the repository
git clone https://github.com/scientistayat-engineer/enterprise-ai-chatbot.git
cd enterprise-ai-chatbot

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Add your API key
copy .env.example .env         # Windows  (macOS/Linux: cp .env.example .env)
# then open .env and set GROQ_API_KEY=your_real_key

# 5. Run the app
uvicorn app:app --reload
```

Open **http://127.0.0.1:8000** and click **Try Nova**. 🎉

## 🔧 Configuration

| Variable | Required | Default | Description |
|---|:---:|---|---|
| `GROQ_API_KEY` | ✅ | — | Your Groq API key |
| `GROQ_MODEL` | ❌ | `llama-3.3-70b-versatile` | Any chat model available on Groq |
| `ALLOWED_ORIGINS` | ❌ | — | Comma-separated origins, only needed when the frontend is on another domain (e.g. Firebase) |

## 📡 API Reference

### `POST /api/chat`

Request:

```json
{
  "messages": [
    { "role": "user", "content": "My card was stolen" },
    { "role": "assistant", "content": "I'm sorry to hear that. I can help you freeze it." },
    { "role": "user", "content": "Yes please" }
  ]
}
```

Response `200`:

```json
{ "reply": "Done! I've outlined how to freeze your card..." }
```

### `GET /api/health`

```json
{ "status": "ok", "model": "llama-3.3-70b-versatile", "api_key_configured": true }
```

Interactive docs are available at `/docs` (Swagger UI) while the app is running.

## 🚨 Error Handling

| Situation | HTTP | What the user sees |
|---|:---:|---|
| Empty message | 400 | "Please type a message first." (also blocked in the UI) |
| Message too long (> 2000 chars) | 422 | Validation error / UI warning |
| Missing `GROQ_API_KEY` | 503 | "The AI service is not configured yet…" |
| Invalid API key | 502 | "The AI service rejected the API key…" |
| Rate limit reached | 429 | "Nova is receiving a lot of requests…" |
| Groq unreachable | 503 | "Could not reach the AI service…" |
| Server offline / network error | — | "Can't reach the server. Check your connection…" |

## 🔐 Security

- API keys are read from environment variables and **never** sent to the browser.
- `.env` is listed in `.gitignore`; only `.env.example` is committed.
- Input is validated with Pydantic (roles, length, history size).
- The system prompt forbids requesting PINs, CVVs, passwords or OTPs.
- All chat text is HTML-escaped before rendering in the browser.

> ⚠️ If you ever commit a real key by mistake, **revoke it immediately** in the Groq console.

## 🧪 Testing

```bash
pip install -r requirements-dev.txt
pytest -q
```

The suite covers the home page, static files, health check, empty messages, a missing API key and a successful reply (with the Groq client mocked).

## 🚀 Deployment

### Vercel (recommended, full app)

1. Push the project to GitHub.
2. Go to [vercel.com/new](https://vercel.com/new) and import the repository.
3. Under **Environment Variables**, add `GROQ_API_KEY` (and optionally `GROQ_MODEL`).
4. Click **Deploy**. Your demo link will look like `https://your-app.vercel.app`.

### Firebase Hosting (optional, frontend only)

Firebase serves the website while chat requests go to the Vercel backend.

```bash
npm install -g firebase-tools
firebase login
firebase init hosting            # choose your project; keep "firebase-public" as the public directory

python scripts/build_firebase.py https://your-app.vercel.app
firebase deploy --only hosting
```

Then add your Firebase URL to `ALLOWED_ORIGINS` in the Vercel project settings and redeploy.

## 🔁 CI/CD Pipeline

Every change is checked automatically with **GitHub Actions**, and only code that passes is deployed.

```mermaid
flowchart LR
    A[Push / Pull Request] --> B{CI}
    B -->|Ruff lint| C[All checks pass]
    B -->|pytest on Python  3.11 / 3.12| C
    B -->|JS syntax check| C
    B -->|Secrets check| C
    C -->|all green on main| D[CD: Vercel production]
    D --> E[CD: Firebase Hosting, optional]
```

### Continuous Integration (`.github/workflows/ci.yml`)

Runs on every push and pull request to `main`.

| Job | What it does |
|---|---|
| **Lint (Ruff)** | Checks code style and common bugs |
| **Tests** | Runs the pytest suite on Python 3.11 and 3.12 |
| **Frontend check** | Validates `script.js` syntax and that the required files exist |
| **Secrets check** | Fails the build if a `.env` file or a Groq key (`gsk_...`) is committed |

### Continuous Deployment (`.github/workflows/cd.yml`)

Starts only when **CI succeeds on `main`** (or manually from the Actions tab).

1. **Deploy to Vercel**: builds and deploys to production with the Vercel CLI.
2. **Deploy to Firebase Hosting** *(optional)*: publishes the static frontend that talks to the Vercel API.

Steps are skipped with a notice if the matching secrets are missing, so the pipeline never fails just because an optional target is not set up.

<!-- CI/CD automatic deployment test -->

### Setup

In your GitHub repository go to **Settings → Secrets and variables → Actions** and add:

| Name | Type | Used for |
|---|---|---|
| `VERCEL_TOKEN` | Secret | Vercel account token ([vercel.com/account/tokens](https://vercel.com/account/tokens)) |
| `VERCEL_ORG_ID` | Secret | Found in `.vercel/project.json` after running `vercel link` |
| `VERCEL_PROJECT_ID` | Secret | Found in `.vercel/project.json` after running `vercel link` |
| `FIREBASE_SERVICE_ACCOUNT` | Secret | Service-account JSON (optional) |
| `FIREBASE_PROJECT_ID` | Variable | Your Firebase project ID (optional) |
| `PRODUCTION_URL` | Variable | Your Vercel production URL, used by the Firebase build (optional) |

Remember to add `GROQ_API_KEY` in the **Vercel project settings** (not in GitHub).

> 💡 If you also enabled Vercel's built-in Git integration, you may disconnect it so that only this pipeline deploys, and deployments always follow a green CI run.

Dependabot (`.github/dependabot.yml`) opens weekly pull requests to keep Python packages and GitHub Actions up to date.

## 🗺️ Roadmap

- [ ] CI/CD with GitHub Actions
- [ ] Real-time token streaming (Server-Sent Events)
- [ ] Firebase Authentication and cloud-saved chat history
- [ ] Retrieval-Augmented Generation (RAG) over a bank FAQ knowledge base
- [ ] Multi-language support (English / Urdu)
- [ ] Admin analytics dashboard and human-agent handoff

## 👩‍💻 Author

**Anushay Ayat** — AI & Data Science student

[![GitHub](https://img.shields.io/badge/GitHub-scientistayat--engineer-181717?style=for-the-badge&logo=github)](https://github.com/scientistayat-engineer)

---

<div align="center">

⭐ If you like this project, give it a star on GitHub!

Released under the [MIT License](LICENSE).

</div>
