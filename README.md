# 🇮🇳 GovForm Copilot

GovForm Copilot is a startup-style MVP that helps Indian citizens understand government services, identify relevant services, view eligibility/document guidance, reach official sources, and save application-tracking information.

> **Core principle:** AI guides. Official sources decide.

## Current MVP

- React + Vite frontend
- Python + Django + Django REST Framework backend
- MySQL-ready database configuration
- Government-service catalog
- Search and service details
- Chatbot with verified service knowledge
- Source/verification display
- Application tracker
- Basic authentication-ready structure
- Admin interface
- CORS configuration
- Seed data for Andhra Pradesh demo services
## ✨ Demo Services

The current demo includes five Andhra Pradesh government services:

- Income Certificate
- Residence Certificate
- Caste Certificate
- Birth Certificate
- Death Certificate

The service search supports natural-language queries such as:

- "I need an income certificate for my college scholarship"
- "I need proof that I live in Andhra Pradesh"
- "My college asked me for a caste certificate"
- "I need to register a birth"
- "I need a death certificate"

The system identifies the relevant service and displays available eligibility, document, application, and official-source information.

## 🧠 AI & Service Matching

GovForm Copilot combines structured government-service knowledge with AI-assisted responses.

The service-matching layer supports natural-language descriptions instead of requiring users to know the exact government service name.

If the AI service is unavailable, the application falls back to the verified service information stored in the project database.

## 🛡️ Source-backed Guidance

Each demo service contains:

- Service description
- Eligibility guidance
- Required documents
- Application process
- Fees information
- Processing-time information
- Official source
- Last verified date

The project clearly communicates that it is an informational prototype and that official government sources should be checked before applying.

## Important

This project is a prototype. It is not an official government website and must not claim to be one. Government requirements, fees, processing times, and links must be verified against current official sources before production use.

## Run

### Backend

```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env   # Windows
# or: cp .env.example .env
python manage.py migrate
python manage.py seed_demo_data
python manage.py runserver
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173  
Backend: http://127.0.0.1:8000

### MySQL

Create a database named `govform_copilot`, then set the MySQL values in `backend/.env`.

For easiest first run, `DB_ENGINE=sqlite` is supported. Switch to `DB_ENGINE=mysql` when your MySQL server is ready.

## Project structure

```text
govform-copilot/
├── backend/
│   ├── config/
│   ├── apps/
│   │   ├── services/
│   │   ├── chatbot/
│   │   └── applications/
│   └── ai/
├── frontend/
├── database/
├── docs/
├── scripts/
└── media/
```
## 📸 Screenshots

### Home Page

![GovForm Copilot Home](screenshots/home.png)

### Government Service Search

![Government Service Search](screenshots/service-search.png)

### AI Assistant

![GovForm Copilot AI Assistant](screenshots/chatbot.png)
