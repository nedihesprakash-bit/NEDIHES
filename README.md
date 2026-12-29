# OpenHR – Open-source HR Management System

OpenHR is a lightweight, self-hostable HR management starter application built with Python, Flask, SQLite, HTML, CSS and JavaScript. It provides a clean workspace for managing employee records and leave requests.

> **Project status:** MVP / early development. This repository is intended as a foundation for an open-source HRMS, not yet a complete or production-hardened HR/payroll platform.

## Features

- Dashboard with employee, department and leave-request summaries.
- Employee directory with search and department filtering.
- Add, edit, view and delete employee records.
- Leave request creation and approval/rejection workflow.
- SQLite database created automatically on first run.
- Responsive layout for desktop, tablet and mobile.
- Demo records automatically added to an empty database.

## Tech stack

- Python 3.10+
- Flask
- Flask-SQLAlchemy
- SQLite
- HTML, CSS and vanilla JavaScript

## Quick start

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/openhr.git
cd openhr
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt**

```bat
py -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser. The SQLite database is created automatically and demo data is inserted on the first run.

## Project structure

```text
openhr/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── employees.html
│   ├── leave.html
│   └── 404.html
└── static/
    ├── style.css
    └── app.js
```

## Demo data

On first startup, OpenHR inserts four sample employees and two sample leave requests if the database has no employees. These are fictional records. Delete or replace them before using the application with real employee data.

## Important security and production notes

This is an MVP intended for local evaluation and open-source collaboration. Before exposing it to a public network or using real employee information:

- Replace the development secret key with a strong secret stored in an environment variable.
- Turn off Flask debug mode and use a production WSGI server.
- Implement authentication, role-based permissions and secure password handling.
- Add CSRF protection, request validation, audit logs, backups and database migrations.
- Configure HTTPS, secure cookies, rate limiting and appropriate security headers.
- Review applicable privacy, employment and data-protection requirements in your jurisdiction.
- Add automated tests and review the application for security vulnerabilities.

The current MVP does not include authentication. Do not deploy it publicly with real employee records in its current form.

## Contributing

Contributions are welcome. Please open an issue to discuss significant changes, and submit pull requests with a clear description and tests where practical.

## Roadmap

- [ ] Authentication and role-based access (HR admin, manager, employee)
- [ ] Employee self-service portal
- [ ] Attendance and shift management
- [ ] Payroll and payslip management
- [ ] Performance reviews and KPI tracking
- [ ] Document storage and onboarding workflows
- [ ] CSV import/export and reporting
- [ ] Automated tests and CI workflow

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.
