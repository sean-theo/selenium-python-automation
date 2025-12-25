# Selenium UI Automation Framework (Python)

This repository contains a **UI automation framework built with Selenium and Python**, designed to demonstrate foundational and enterprise‑relevant QA automation practices.

The project emphasizes **stability, maintainability, and clear test design**, using widely adopted tools and patterns commonly found in established engineering environments.

---

## Project Overview

* Automates core authentication workflows for the SauceDemo sample application
* Covers both **positive and negative login scenarios**
* Uses **explicit waits** to ensure reliable and predictable test execution
* Implements the **Page Object Model (POM)** to separate test logic from UI interaction details

This repository serves as a **portfolio project** showcasing practical Selenium automation skills in Python.

---

## Test Coverage

Current automated scenarios include:

* Successful login with valid credentials
* Validation of error handling for invalid login attempts
* Post‑login page verification

Tests focus on **user‑visible behavior** and functional outcomes rather than internal implementation details.

---

## Project Structure

```
selenium-python-automation/
├── pages/              # Page Object classes
│   └── login_page.py
├── tests/              # Test cases
│   └── test_login.py
├── conftest.py         # pytest fixtures and setup
├── requirements.txt    # Project dependencies
└── README.md
```

---

## Tech Stack

* **Python** – Test development language
* **Selenium WebDriver** – UI automation
* **pytest** – Test execution and fixtures

---

## Running the Tests Locally

### Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run tests

```bash
pytest
```

---

## Purpose

This project demonstrates:

* Practical Selenium automation using Python
* Use of **explicit waits** to reduce flakiness
* Application of the **Page Object Model** for maintainable test code
* pytest‑based test organization and execution

It is intentionally scoped to highlight **core automation fundamentals** rather than large‑scale test coverage.

---

## Notes

* SauceDemo is a publicly available application used for automation practice
* Credentials and URLs are hardcoded for demonstration purposes only

---

This repository is intended to complement modern automation projects (such as Playwright) by showcasing **enterprise‑standard Selenium testing practices**.
