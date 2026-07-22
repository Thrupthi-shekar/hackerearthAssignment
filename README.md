![Uploading Screenshot 2026-07-22 at 11.05.00 PM.png…]()
![Uploading Screenshot 2026-07-22 at 11.04.46 PM.png…]()






# UrbanCart Retail — Customer Feedback Tracker

A lightweight, robust web-based feedback application built for **UrbanCart Retail**. This system enables store staff and customers to submit feedback, while providing operations managers with a central dashboard to view, filter by rating/status, mark entries as reviewed, and export filtered records for monthly reviews.

---

## 🚀 Features

* **Public Submission Form:** Clean, responsive web form for staff or customers (Name, Email, 1–5 Rating, Comments).
* **Internal Operations Dashboard:** Real-time metrics and a unified view of all submissions.
* **Rating & Status Filtering:** Filter by star rating (1–5) and review status (`Pending` vs `Reviewed`).
* **One-Click Action:** Toggle feedback entries to **"Reviewed"** status once addressed.
* **Export Filtered Feedback to CSV:** Export filtered or full feedback dataset to CSV for monthly review meetings.
* **REST API:** Built with Django REST Framework (DRF) under `/api/v1/feedback/` for mobile/third-party integrations.

---

## 🛠️ Tech Stack

* **Backend Framework:** Python 3.11+ / Django 4.2+ & Django REST Framework
* **Frontend:** HTML5, Modern Glassmorphism CSS, Vanilla JavaScript
* **Database:** SQLite3 (MVP default)
* **CORS & Security:** Django Built-in Security Middleware & `django-cors-headers`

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
│   ├── views.py             # DRF API views & HTML template rendering
│   ├── urls.py              # Web & API routes (/api/v1/feedback/)
│   ├── tests.py             # Automated unit & integration tests
│   └── templates/feedback/  # Responsive UI templates (submit & dashboard)
├── manage.py
├── requirements.txt         # Dependencies
└── README.md
```

---

## ⚙️ Setup & Running Locally

### 1. Prerequisites
* Python 3.10+ installed on your system.

### 2. Quickstart Steps

```bash
# 1. Activate virtual environment
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies (if needed)
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py migrate

# 4. (Optional) Run unit tests to verify system integrity
python manage.py test

# 5. Start the local server
python manage.py runserver
```

Once running, access:
* **Submission Form (Public):** `http://127.0.0.1:8000/feedback/`
* **Operations Dashboard (Staff):** `http://127.0.0.1:8000/dashboard/`
* **REST API Endpoint:** `http://127.0.0.1:8000/api/v1/feedback/`
* **CSV Export Endpoint:** `http://127.0.0.1:8000/api/v1/feedback/export_csv/`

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
