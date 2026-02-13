# SauceDemo Automation Framework

## 📌 Project Overview
This project demonstrates Manual Testing and Automation Testing of the SauceDemo web application.

Website Tested:
https://www.saucedemo.com/

The framework is built using Python, Selenium, and PyTest following the Page Object Model (POM) design pattern.

---

## 🛠 Tech Stack

- Python 3.10
- Selenium
- PyTest
- WebDriver Manager
- PyTest-HTML (for reporting)

---

## 📁 Project Structure

saucedemo_automation/
│
├── pages/              # Page Object classes
├── tests/              # Test scripts
├── utils/              # Base and driver setup
├── screenshots/        # Captured on failure
│
├── conftest.py         # PyTest fixtures & hooks
├── pytest.ini          # PyTest configuration
├── requirements.txt    # Dependencies
└── README.md           # Project documentation

---

## ✅ Automated Test Scenarios

1. Valid Login
2. Invalid Login
3. Add Product to Cart
4. End-to-End Checkout Flow

---

## ⚙️ Framework Features

- Page Object Model (POM)
- Explicit Waits (No hard sleeps)
- Screenshot capture on failure
- HTML Reporting
- Clean and modular structure
- Incognito browser setup (to avoid Chrome password popups)

---

## 🚀 How to Execute


### Step 1 – Install Dependencies

```bash
pip install -r requirements.txt



### Step 2 – Run Tests

'''bash
pytest -v --html=report.html

