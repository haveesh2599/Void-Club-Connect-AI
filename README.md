# Void Club Connect AI

<p align="center"><b>Discover your people. Find your place. Build your campus story.</b></p>

<p align="center">
<img src="https://img.shields.io/badge/React-Vite-20232A?style=for-the-badge&logo=react" />
<img src="https://img.shields.io/badge/Python-Flask-222222?style=for-the-badge&logo=flask" />
<img src="https://img.shields.io/badge/Firebase-Auth%20%7C%20Firestore-FFCA28?style=for-the-badge&logo=firebase" />
<img src="https://img.shields.io/badge/AI-Sarvam%20AI-FF671F?style=for-the-badge" />
</p>

A responsive student-club discovery and recommendation prototype for REVA University. Students can explore nine communities, create an interest profile, receive explainable recommendations, save clubs, submit sample applications and ask a Sarvam-powered campus assistant. Admins can manage clubs, events and announcements through CRUD screens.

> **Prototype notice:** This is a student project demonstration, not an official REVA University service. Some descriptions, team details and non-technical team structures are proposed examples, not verified official information. Sample applications and events are not real recruitment records.

## Features

- Responsive React interface with a restrained forest-green, warm-white and muted-sand palette.
- Student sign-up and sign-in using Firebase Authentication.
- Club directory with search, category filters and detail views.
- Interest profile with icon-led choices for interests, skills, goals and activities.
- Explainable club recommendations using a deterministic weighted Python scoring engine.
- Sarvam assistant grounded in the club catalogue; API key stays on Flask.
- Save clubs and submit/view sample membership applications.
- Admin CRUD for clubs, events and announcements.
- Firestore persistence with security rules.
- Bundled demo catalogue so the directory renders before Firebase is configured.

## Technology

| Layer | Technology |
|---|---|
| Frontend | React, Vite, CSS, Lucide React |
| Backend | Python, Flask |
| Authentication / database | Firebase Authentication, Cloud Firestore |
| AI assistant | Sarvam AI SDK |
| Deployment | Vercel + Render |

## Architecture

```mermaid
flowchart LR
  A[React + Vite] --> B[Firebase Auth]
  A --> C[(Cloud Firestore)]
  A --> D[Flask API]
  D --> E[Python Recommendation Engine]
  D --> F[Sarvam API]
```

## Project structure

```text
void-club-connect-ai/
├── frontend/
│   ├── public/favicon.svg
│   ├── src/
│   │   ├── components/
│   │   ├── data/clubs.js
│   │   ├── lib/firebase.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── .env.example
│   ├── package.json
│   └── vercel.json
├── backend/
│   ├── app.py
│   ├── recommender.py
│   ├── requirements.txt
│   ├── .env.example
│   └── render.yaml
├── firestore.rules
├── .gitignore
└── README.md
```

## Quick start

### Prerequisites
- Node.js 18+
- Python 3.10+
- Firebase project (for login and cloud data)
- Sarvam API key (for AI assistant)

### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, add your Sarvam key, then run:

```bash
python app.py
```

Flask API: `http://localhost:5000/api`

### 2. Frontend

Open a second terminal:

```bash
cd frontend
npm install
```

Copy `.env.example` to `.env`, fill in Firebase web configuration and start:

```bash
npm run dev
```

Vite normally runs at `http://localhost:5173`.

## Environment variables

### Backend `.env`

| Variable | Purpose |
|---|---|
| `SARVAM_API_KEY` | Private Sarvam API key |
| `SARVAM_MODEL` | Defaults to `sarvam-105b-conversations` |
| `FRONTEND_ORIGIN` | Allowed frontend origin |
| `PORT` | Defaults to `5000` |

### Frontend `.env`

| Variable | Purpose |
|---|---|
| `VITE_API_BASE_URL` | Flask API base URL |
| `VITE_FIREBASE_API_KEY` | Firebase web API key |
| `VITE_FIREBASE_AUTH_DOMAIN` | Firebase auth domain |
| `VITE_FIREBASE_PROJECT_ID` | Firebase project ID |
| `VITE_FIREBASE_STORAGE_BUCKET` | Firebase storage bucket |
| `VITE_FIREBASE_MESSAGING_SENDER_ID` | Firebase sender ID |
| `VITE_FIREBASE_APP_ID` | Firebase app ID |

Never put Sarvam keys or Firebase Admin service-account credentials in frontend variables or GitHub.

## Firebase setup

1. Create a Firebase project and register a Web App.
2. Enable **Authentication → Email/Password and Google**.
3. Create a **Cloud Firestore** database.
4. Publish the root `firestore.rules`.
5. Copy Firebase web configuration into `frontend/.env`.
6. Sign up in the app. To enable the admin workspace, open `users/{yourFirebaseUid}` in Firestore and set `role` to `admin`, then sign out and back in.

If Firebase isn't configured, the public catalogue and recommendation demo still render; authentication and persistent user data require Firebase.

## Admin CRUD

The admin workspace supports create, edit and delete for:
- Clubs (including tags and team names)
- Events
- Announcements

There is no hard-coded admin password. The prototype checks the signed-in user's Firestore `role` field. Firestore rules also restrict catalogue writes to admins.

## API

Base: `http://localhost:5000/api`

| Method | Route | Description |
|---|---|---|
| GET | `/health` | API health check |
| GET | `/clubs` | Seed club catalogue |
| POST | `/recommend` | Weighted club recommendations |
| POST | `/assistant` | Sarvam assistant |

Example:

```json
{
  "profile": {
    "interests": ["Artificial Intelligence", "Coding"],
    "skills": ["Python", "Problem Solving"],
    "careerGoals": ["AI Engineer"],
    "activities": ["Building Projects"],
    "availability": "4-6 hours"
  }
}
```

## Recommendation method

| Factor | Weight |
|---|---:|
| Interests | 40% |
| Skills | 25% |
| Career goals | 20% |
| Preferred activities | 10% |
| Availability | 5% |

The score is a compatibility indicator, not a probability of acceptance or a trained ML prediction. Reasons are returned alongside each score. The recommendation engine works even if Sarvam is unavailable.

## Deployment

### Render backend
- Create a Web Service from GitHub.
- Root directory: `backend`
- Build: `pip install -r requirements.txt`
- Start: `gunicorn app:app`
- Add `SARVAM_API_KEY`, `SARVAM_MODEL`, and `FRONTEND_ORIGIN`.
- Set `SARVAM_MODEL` to `sarvam-105b-conversations`.
- Set `FRONTEND_ORIGIN` to the deployed Vercel website URL.

### Vercel frontend
- Import the repository.
- Root directory: `frontend`
- Framework: Vite
- Add the `VITE_*` environment variables.
- Set `VITE_API_BASE_URL` to your Render URL ending in `/api`.

## Security and limitations

- Sarvam key is only read by Flask.
- Never commit `.env` files, private keys or service-account JSON.
- Review Firestore rules before any public use.
- This prototype does not verify student status, real club vacancies, official recruitment rules or actual event schedules.
- Sarvam can make mistakes; confirm official details with club coordinators.
- Club descriptions, team structures and tags not supplied as confirmed facts are illustrative.

## Team

**Void Coders** · **REVA University** · **Void Club Connect AI**

<p align="center">Built to make campus discovery simpler.</p>
