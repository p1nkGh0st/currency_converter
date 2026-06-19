# 🔄 Real-Time Currency Converter

A robust, terminal-based Currency Converter written in Python. It fetches live exchange rates dynamically using a public API and provides safe, error-free currency conversion between US Dollars (USD) and South Korean Won (KRW).

---

## 🚀 Features

* **Live Data Integration:** Fetches real-time market exchange rates directly from `ExchangeRate-API`.
* **Robust Input Validation:** Built-in exception handling (`try-except`) that gracefully handles invalid inputs (e.g., characters, typos, negative numbers) without crashing.
* **Interactive Menu Loop:** Keeps the application running until the user explicitly chooses to exit.
* **Formatted Outputs:** Displays calculations cleanly with proper currency symbols and thousands separators (commas).

---

## 🛠️ Built With

* **Language:** Python 3
* **Libraries:** `requests` (for handling HTTP API requests)
* **API Used:** [ExchangeRate-API](https://www.exchangerate-api.com) (Free Open Endpoint)

---

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/p1nkGh0st/currency-converter.git](https://github.com/p1nkGh0st/currency-converter.git)
   cd currency-converter