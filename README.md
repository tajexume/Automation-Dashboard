# Automation Metrics Dashboard

A lightweight Python-based dashboard for ingesting, parsing, and visualizing automated test results and operational metrics.

This project is designed to simulate a real-world internal engineering tool used for monitoring test stability, tracking failures, and analyzing historical test trends in autonomous systems, robotics, or software validation environments.

---

# Features

## MVP Features

- Upload `.log`, `.txt`, or `.json` test result files
- Parse test data and extract:
  - pass/fail counts
  - timestamps
  - error messages
- Store test runs in a database
- View historical test runs
- Display dashboard metrics and charts
- Dockerized local deployment

---

# Planned Features

- Slack/Discord alerting
- PostgreSQL support
- User authentication
- AWS deployment
- CI/CD pipelines
- Grafana/Prometheus monitoring
- Kubernetes deployment

---

# Tech Stack

## Backend
- Python
- FastAPI

## Database
- SQLite (MVP)
- PostgreSQL (planned)

## Frontend
- HTML
- Bootstrap
- Jinja2 Templates
- Chart.js

## Infrastructure
- Docker
- Docker Compose

---

# Project Structure

```text
automation-dashboard/
│
├── app/
│   ├── main.py
│   ├── routes/
│   ├── services/
│   ├── models/
│   ├── templates/
│   └── static/
│
├── logs/
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── README.md
└── .gitignore
