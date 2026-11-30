# Python Learning & QA Automation Portfolio

A Python learning project focused on developing practical programming and QA Automation skills.

## Projects

### 1. Personal Finance Calculator

A Python application that calculates monthly remaining income and potential savings.

**Features:**
- Validates user input
- Calculates remaining monthly income
- Calculates potential savings over 12 months
- Handles invalid input and errors

### 2. API Testing

Automated API tests using Python, Requests and Pytest.

**Test coverage includes:**
- GET and POST requests
- HTTP status codes
- JSON response validation
- Response headers
- Query parameters
- Data types and required fields
- Parametrized tests

### 3. Negative API Testing

Tests designed to check how an API behaves in error situations.

**Test scenarios include:**
- HTTP error status codes (400, 404, 500)
- Missing required fields
- Invalid data types
- Connection errors
- Request timeouts
- Error response validation

## Technologies

- Python 3
- Pytest
- Requests
- Git
- GitHub

## How to Run

Clone the repository:

```bash
git clone https://github.com/AnastasiiaChepak/python-learning.git
```

Navigate to the project folder:

```bash
cd python-learning
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run all tests:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=finance_calculator --cov=tests --cov-report=term-missing
```

Run the finance calculator:

```bash
python finance_calculator.py
```

## Test Results

- **47 automated tests passing**
- **99% total test coverage**

## Author

Anastasiia

Aspiring Junior QA Automation Engineer, currently developing practical skills in Python, API testing and test automation.