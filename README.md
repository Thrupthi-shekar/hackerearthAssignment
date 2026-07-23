# UrbanCart Retail — Customer Feedback Tracker

A lightweight, robust web-based feedback application built for **UrbanCart Retail**. This system enables store staff and customers to submit feedback, while providing operations managers with a central dashboard to view, filter by rating/status, mark entries as reviewed, and export filtered records for monthly reviews.

---

## 🌐 Live Production Deployment (Render)

* **Live Public Submission Form:** [https://hackerearthassignment.onrender.com/feedback/](https://hackerearthassignment.onrender.com/feedback/)
* **Live Staff Operations Dashboard:** [https://hackerearthassignment.onrender.com/dashboard/](https://hackerearthassignment.onrender.com/dashboard/)
* **Live REST API Endpoint:** [https://hackerearthassignment.onrender.com/api/v1/feedback/](https://hackerearthassignment.onrender.com/api/v1/feedback/)
* **Live CSV Export Endpoint:** [https://hackerearthassignment.onrender.com/api/v1/feedback/export_csv/](https://hackerearthassignment.onrender.com/api/v1/feedback/export_csv/)

---

## 🚀 Features

* **Public Submission Form:** Clean, responsive web form for staff or customers (Name, Email, 1–5 Rating, Comments).
* **Internal Operations Dashboard:** Key aggregated metrics and a unified view of all submissions.
* **Rating & Status Filtering:** Filter by star rating (1–5) and review status (`Pending` vs `Reviewed`).
* **One-Click Action:** Toggle feedback entries to **"Reviewed"** status once addressed.
* **Export Filtered Feedback to CSV:** Export filtered or full feedback dataset to CSV for monthly review meetings.
* **REST API:** Built with Django REST Framework (DRF) under `/api/v1/feedback/` for mobile/third-party integrations.

---

## 🛠️ Tech Stack & Production Setup

* **Backend Framework:** Python 3.11+ / Django 5.2 & Django REST Framework
* **Production Web Server:** Gunicorn WSGI Server
* **Static Asset Handling:** WhiteNoise static middleware
* **Frontend UI:** HTML5, Modern Glassmorphism CSS, Vanilla JavaScript
* **Database:** SQLite3 (MVP default, thread-safe)
* **Cloud Hosting Platform:** Render PaaS

---

## 📁 Repository Structure

```
.
├── config/                  # Django project configuration & settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── feedback/                # Primary application directory
│   ├── models.py            # Feedback database model & indexes
│   ├── serializers.py       # DRF serializers with input validation
│   ├── forms.py             # Django ModelForm for Web UI
│   ├── utils.py             # Shared DRY filter helper with Q objects
│   ├── views/               # Modular views (api.py, web.py, export.py)
│   ├── urls.py              # Web & API routes (/api/v1/feedback/)
│   └── templates/feedback/  # Responsive UI templates (submit & dashboard)
├── build.sh                 # Render automated build & migration script
├── manage.py
├── requirements.txt         # Dependencies (Django, DRF, Gunicorn, WhiteNoise)
└── README.md
```

---

## ⚙️ Setup & Running Locally


### 1. Clone the repository

```bash
git clone <your-github-repo-url>
```

### 2. Navigate to the project directory

```bash
cd <repository-name>
```

### 3. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

> This will automatically create a new `db.sqlite3` database.

### 7. Run automated tests (optional)

```bash
python manage.py test
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

Once running locally, access:
* **Submission Form (Public):** `http://127.0.0.1:8000/feedback/`
* **Operations Dashboard (Staff):** `http://127.0.0.1:8000/dashboard/`
* **REST API Endpoint:** `http://127.0.0.1:8000/api/v1/feedback/`

---

## 💡 Key Design Decisions & Time-Pressure Trade-offs

1. **SQLite Database Choice:**  
   * *Decision:* Used SQLite for zero-configuration, thread-safe MVP execution.  
   * *Trade-off:* While SQLite easily handles UrbanCart's current workload (< 10k items/month), scaling to high-concurrency multi-region store deployments will require switching the database engine in `settings.py` to PostgreSQL.
2. **Monolithic Template Integration alongside DRF APIs:**  
   * *Decision:* Paired DRF REST endpoints with Django template views in a single codebase.  
   * *Benefit:* Enabled rapid end-to-end UI creation without setting up a separate React/Vue frontend build pipeline.
3. **Authentication Strategy:**  
   * *Decision:* For v1 demo simplicity, API and dashboard routes are publicly accessible without RBAC middleware.  
   * *Production Recommendation:* Add Django Session / JWT authentication for staff routes before deploying to public internet endpoints.
