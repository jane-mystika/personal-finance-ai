

# 📘 Finance Insights Assistant

## Overview

**Finance Insights Assistant** is a data-driven personal finance analysis system that helps users understand their income, expenses, spending patterns, and recurring subscriptions through clear, explainable summaries.

The system is **not an autonomous financial decision-maker**. Instead, it uses **SQL as the source of truth** for all calculations and leverages an **AI language model only as an explanation layer** to convert verified numerical results into human-readable insights.

The project emphasizes **correctness, transparency, and privacy-first design**.

---

## Key Motivation

Financial discussions — especially in families or personal settings — often become stressful due to:

* unclear numbers
* fragmented data sources
* misunderstandings rather than facts

This project explores how **structured data + clear explanations** can reduce confusion and support calmer, informed financial conversations.

---

## What This Project Does

* Ingests structured transaction data
* Stores transactions in a relational database
* Performs deterministic financial analytics using SQL
* Detects recurring fixed expenses (subscriptions)
* Generates natural-language explanations grounded strictly in database results
* Provides a simple browser-based UI for interaction

---

## What This Project Intentionally Does *Not* Do

* ❌ No financial advice or predictions
* ❌ No autonomous decision-making
* ❌ No access to live bank APIs
* ❌ No guessing or hallucinating values
* ❌ No user data stored outside the local system

All outputs are derived **only** from existing transaction data.

---

## Architecture Overview

```
User Question
     ↓
Rule-based Intent Detection
     ↓
SQL Query (Source of Truth)
     ↓
Structured Context Assembly
     ↓
AI-assisted Explanation (LLM)
     ↓
User-facing Response
```

### Design Principles

* **SQL over AI for computation**
* **AI over templates for explanation**
* **Bounded question set**
* **Fail-safe responses**
* **Human-readable transparency**

---

## Technology Stack

### Backend

* Python
* SQLite (relational database)
* SQL (aggregations & analytics)

### AI Layer

* OpenAI API
* Used strictly for **language generation**
* Receives only summarized context (never raw database access)

### UI

* Streamlit
* Lightweight, browser-based interface

### Infrastructure

* Docker (containerized execution)
* Environment-variable–based secret injection

---

## Supported Questions

The system currently supports a **bounded and explicit set of questions**:

* *Why was December expensive?*
* *What did I spend the most on last month?*
* *How much did I spend on shopping?*
* *How much did I spend on food?*
* *Do I have any subscriptions?*

If a question falls outside this scope, the system responds gracefully with supported alternatives.

---

## Privacy & Security Considerations

* No user data is sent to the AI model directly
* Only aggregated numerical summaries are shared for explanation
* API keys are injected at runtime via environment variables
* No secrets are committed to version control
* SQLite database remains local to the user

This design avoids exposing raw personal financial data to external services.

---

## Running the Project Locally

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd finance-insights-assistant
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set API Key

```bash
setx OPENAI_API_KEY "your_api_key_here"
```

### 4. Run Streamlit

```bash
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## Running with Docker (Recommended)

### 1. Build Image

```bash
docker build -t finance-insights-app .
```

### 2. Run Container

```bash
docker run -p 8502:8501 -e OPENAI_API_KEY=$Env:OPENAI_API_KEY finance-insights-app
```

Open in browser:

```
http://localhost:8502
```

---

## Project Status

✔ Core functionality complete
✔ UI complete
✔ Dockerized
✔ Ready for demonstration

---

## Possible Future Enhancements (Out of Scope)

* Bank statement ingestion (PDF / API)
* Semantic intent routing
* User authentication
* Multi-user support
* Visual dashboards
* Automated categorization

These are intentionally excluded to preserve clarity and correctness.

---

## Learning Outcomes

This project demonstrates:

* Real-world data ingestion challenges
* Relational data modeling
* SQL-based analytics
* Responsible AI usage
* Separation of concerns
* Reproducible system design
* Ethical handling of sensitive data

---

## Final Note

This project prioritizes **truth over hype** and **clarity over automation**.
It is designed as a foundation for learning and responsible system building — not as a finished commercial product.

---

