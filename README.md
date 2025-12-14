# Devai Assignment – UI & API Automation Testing

## Project Overview
This project demonstrates automated testing for both UI and API using Python.
It includes:
- UI automation using Selenium
- API automation using pytest, requests, and responses

## Project Structure
Devai_Assignment_2/
│
├── tests/
│ ├── api_tests.py
│ └── ui_tests.py
│
├
├── requirements.txt
└── README.md

## Setup Instructions

### 1. Create Virtual Environment
python -m venv venv

Activate:
venv\Scripts\activate

2. Install Dependencies
pip install -r requirements.txt

3. Running the Tests
Run API Tests
pytest tests/api_tests.py

Run UI Tests
pytest tests/ui_tests.py

# Test Design Choices
API Tests

Used responses to mock API calls

Avoids real API rate limits

Validates success, data correctness, and delete behavior

UI Tests

Selenium used to validate page load, logo presence, and navigation

Ensures basic usability and accessibility