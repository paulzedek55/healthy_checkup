# Healthy Checkup – API Monitoring Platform

A Python-based API monitoring application designed to check service availability, measure response times, identify failures, and track service health.

The project is being developed incrementally using software engineering practices, including modular architecture, automated testing, logging, and dependency management.

## Current Features

- **API Health Monitoring:** Sends HTTP requests to configured services and checks their availability.
- **Response Time Measurement:** Measures API response times in milliseconds.
- **Health Classification:** Categorises services as Healthy, Unhealthy, Unreachable, or Critical.
- **Performance Classification:** Categorises response times as Fast, Normal, Slow, or Critical.
- **Error Handling:** Handles connection errors, request errors, and timeouts.
- **Logging:** Records monitoring events and errors using Python's logging module.
- **Uptime Calculation:** Calculates service availability percentages.
- **Automated Testing:** Uses pytest and mocking to test application behaviour.

## Technology Stack

- Python
- Requests
- Pytest
- Git and GitHub

## Project Structure

```text
healthy_checkup/
│
├── app/
│   ├── __init__.py
│   ├── monitor.py
│   ├── services.py
│   └── logging_config.py
│
├── cloud-status-api/
│
├── run.py
├── test_monitor.py
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/paulzedek55/healthy_checkup.git
cd healthy_checkup
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements-dev.txt
```

### 4. Run the application

```bash
python run.py
```

### 5. Run automated tests

```bash
pytest -v
```

## Development Roadmap

The project is actively being developed. Planned improvements include:

- PostgreSQL database integration for persistent monitoring history.
- Automated scheduled health checks.
- Service registration and management.
- Alerting and failure notifications.
- Monitoring dashboard.
- Cloud deployment and infrastructure automation.

## Project Goals

The long-term goal is to develop this application into a cloud-based infrastructure monitoring platform using modern backend development and cloud engineering practices.

---

**Author:** Paul Melchi Zedek
**Repository:** [healthy_checkup](https://github.com/paulzedek55/healthy_checkup)