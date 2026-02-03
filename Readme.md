Chemical Equipment Data Management System
FOSSEE Screening Task Submission
A full-stack solution featuring a Django REST API, a React Web Dashboard, and a PyQt5 Desktop Application for analyzing chemical equipment data.

🚀 Features
Data Processing: Automated CSV parsing using Pandas for Flowrate, Pressure, and Temperature.

Web Dashboard: Interactive charts (Bar/Pie) using Chart.js to visualize equipment distribution.

Desktop App: Integrated Matplotlib visualizations inside a PyQt5 interface.

PDF Reporting: On-demand generation of professional summary reports via ReportLab.

Persistence & History: Stores data in SQLite with a "Last 5 Uploads" history tracker.

Security: Basic Authentication implemented for both Web and Desktop clients.

🛠️ Tech Stack
Backend: Python 3.x, Django, Django REST Framework, Pandas, ReportLab.

Frontend (Web): React.js, Axios, Chart.js.

Desktop: PyQt5, Matplotlib, Requests.

📦 Installation & Setup

1. Backend (Django)

cd chemical_backend
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser  (Use admin / fossee2026)
python manage.py runserver

2. Web Frontend (React)

cd chemical_frontend
npm install
npm start

3. Desktop App (PyQt5)

python desktop_app.py

📊 API Endpoints

POST /api/process-csv/ - Upload CSV and return analysis (Requires Auth).
GET /api/export-pdf/ - Download the latest equipment report (Requires Auth).

🖼️ Preview
[Web Dashboard](./screenshots/web_view.png)
[Desktop App](./screenshots/desktop_view.png)