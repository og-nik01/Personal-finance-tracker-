# Personal Finance Tracker — Python Full Stack

A Personal Finance Tracker built with a **React.js** frontend and a **Django REST Framework** backend, matching the case study spec: JWT auth, transaction management, budget tracking with alerts, analytics dashboard, and PDF/CSV/Excel report export.

## Tech Stack
- **Frontend:** React.js, Axios, Recharts
- **Backend:** Python 3, Django, Django REST Framework, SimpleJWT
- **Database:** SQLite by default (easy local run) — switch to PostgreSQL via `.env`
- **Reports:** reportlab (PDF), pandas + openpyxl (CSV/Excel)

## Project Structure
```
personal-finance-tracker/
├── backend/
│   ├── finance_tracker/     # Django project (settings, urls)
│   ├── accounts/            # Register / Login / Token refresh
│   ├── transactions/        # Transaction CRUD
│   ├── budgets/             # Budget CRUD + spent/status calc
│   ├── reports/             # Monthly report + PDF/CSV/Excel export
│   ├── manage.py
│   ├── requirements.txt
│   └── .env.example
└── frontend/
    ├── public/
    └── src/
        ├── api/axios.js     # Axios instance w/ JWT auto-refresh
        ├── pages/           # Login, Register, Dashboard, Transactions, Budgets, Reports
        └── components/Navbar.js
```

## Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env            # edit if you want Postgres / a real SECRET_KEY

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin
python manage.py runserver
```
Backend runs at `http://localhost:8000`.

## Frontend Setup

```bash
cd frontend
npm install
npm start
```
Frontend runs at `http://localhost:3000` and talks to the API at `http://localhost:8000/api` (override with `REACT_APP_API_URL` in a `.env` file if needed).

## API Reference

### Authentication APIs
| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/register` | Create a new user, returns JWT tokens |
| POST | `/api/login` | Login with username + password, returns JWT tokens |
| POST | `/api/token/refresh` | Exchange a refresh token for a new access token |

### Transaction APIs
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/transactions` | List logged-in user's transactions (`?type=`, `?category=`, `?month=`, `?year=`) |
| POST | `/api/transactions` | Create a transaction |
| PUT/PATCH | `/api/transactions/<id>` | Update a transaction |
| DELETE | `/api/transactions/<id>` | Delete a transaction |

### Budget APIs
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/budgets` | List budgets, each with computed `spent` and `status` (Safe / Over Budget) |
| POST | `/api/budgets` | Create a monthly budget for a category |
| PUT/PATCH | `/api/budgets/<id>` | Update a budget |
| DELETE | `/api/budgets/<id>` | Delete a budget |

### Reports APIs
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/reports/monthly?month=&year=` | Income/expense totals + category breakdown |
| GET | `/api/reports/export/pdf?month=&year=` | Download PDF report |
| GET | `/api/reports/export/csv?month=&year=` | Download CSV report |
| GET | `/api/reports/export/excel?month=&year=` | Download Excel report |

All endpoints except register/login/token-refresh require `Authorization: Bearer <access_token>`.

## Database Models

**User** (Django's built-in `auth.User`): `id, username, email, password`

**Transaction**: `id, user_id, type (income/expense), category, amount, description, date, created_at`

**Budget**: `id, user_id, category, monthly_limit, month, year` (unique per user+category+month+year)

## Notes / Next Steps
- Every backend file has been syntax-checked (`py_compile`), but **Django itself could not be installed in this sandbox (no network access)** — install locally and run `python manage.py migrate` + `runserver` to fully verify before you rely on it.
- Possible enhancements from the case study (email notifications, recurring transactions, AI expense categorization, bank statement import, OCR bill scanner, ML forecasting, finance chatbot) are natural next milestones once the core CRUD + reports are confirmed working.
