<div align="center">

# 🎧 Enterprise AI Support

**A customer support assistant that classifies tickets, estimates resolution time and drafts replies with Google Gemini.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)

</div>

## Overview

Support teams spend a lot of time reading tickets, sorting them and writing similar replies. This project automates the first steps for **NovaCart**, a fictional online store.

It is a command-line prototype with two separate workflows:

1. **AI reply assistant:** takes a complaint, saves it and drafts a polite reply with Gemini.
2. **Ticket intelligence:** predicts a ticket's category and resolution time with machine learning, then saves the result.

![Terminal output showing three tickets with predicted category and resolution hours](./images/ticket-intelligence-output.svg)

*Output from running `ticket_intelligence.py` on its three sample tickets (library warnings removed).*

## Features

- **Gemini replies** with instructions never to invent an order or refund status, and to ask for missing details
- **Ticket classification** into Account, Delivery, Payment, Product or Refund
- **Resolution time prediction** from category and priority
- **SQLite storage** for tickets and their predictions
- **Data exploration** with Pandas
- **Document loading** for the store's refund policy, delivery policy and product manual
- **REST API example** with timeout and connection error handling

## Architecture

```mermaid
flowchart TD
    subgraph W1["AI reply assistant: main.py"]
        A["Customer complaint"] --> B["Clean the text"]
        B --> C["Google Gemini"]
        C --> D["Draft reply"]
    end

    subgraph W2["Ticket intelligence: ticket_intelligence.py"]
        E["Sample tickets"] --> F["TF-IDF"]
        F --> G["Logistic Regression<br/>category"]
        G --> H["One-hot encoding<br/>category + priority"]
        H --> I["Linear Regression<br/>resolution hours"]
    end

    B --> J[("SQLite<br/>support.db")]
    I --> J
```

The two workflows share the database but are not connected to each other yet.

## Technologies

| Technology | Purpose |
| --- | --- |
| Python | Core language |
| Google Gemini (`google-genai`) | Drafts customer replies |
| scikit-learn | TF-IDF, encoding, classification and regression |
| Pandas | Loads and explores ticket data |
| SQLite | Stores tickets |
| joblib | Saves and loads trained models |
| Requests | Calls a REST API |
| python-dotenv | Reads the API key from `.env` |

## Getting Started

**You need** Python 3.12 or newer (developed on 3.13) and, for the reply assistant, a [Gemini API key](https://aistudio.google.com/apikey).

**1. Clone the repository**

```bash
git clone https://github.com/Abhishek250996/enterprise_ai_support.git
cd enterprise_ai_support
```

**2. Create and activate a virtual environment**

```powershell
# Windows PowerShell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install the packages**

```bash
pip install -r requirements.txt
pip install google-genai scikit-learn
```

The second command is needed because these two packages are not in `requirements.txt` yet.

**4. Add your API key**

Create a file named `.env` in the project root. Git ignores this file, so your key stays private.

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

`GEMINI_MODEL` is optional; the value above is the default.

**5. Create the database**

```bash
python app/database.py
```

Run this once before using the reply assistant, which needs the table to exist.

## Usage

Run all commands from the project root.

| Command | What it does |
| --- | --- |
| `python app/main.py` | Asks for a complaint, saves it and drafts a Gemini reply |
| `python app/ticket_intelligence.py` | Classifies three sample tickets and predicts resolution time |
| `python app/eda.py` | Explores the training data |
| `python app/document_processor.py` | Loads the policy and manual documents |
| `python app/api_client.py` | Sends a sample ticket to a public test API |

The reply assistant sends the complaint text to Google's Gemini API, so do not enter real customer data without permission.

### Retrain the models

```bash
python data/create_dataset.py
python app/classification_model.py
python app/regression_model.py
```

Trained models are saved in `models/`.

## Machine Learning

| Task | Method | Input | Test result |
| --- | --- | --- | --- |
| Category | TF-IDF + Logistic Regression | Ticket text | Accuracy 0.50 (2 of 4 correct) |
| Resolution hours | One-hot encoding + Linear Regression | Category and priority | MAE 1.2 hours, R² 0.97 |

**These results are not reliable measures of performance.** The dataset has only 20 handwritten tickets, so each model was trained on 16 and tested on 4. The project shows a complete workflow from data to saved model; useful accuracy would need far more real tickets.

## Project Structure

```text
enterprise_ai_support/
├── app/
│   ├── main.py                   # AI reply assistant
│   ├── ai_client.py              # Gemini client and instructions
│   ├── ticket_processor.py       # Text cleaning
│   ├── ticket_intelligence.py    # Category and time predictions
│   ├── classification_model.py   # Trains the category model
│   ├── regression_model.py       # Trains the resolution time model
│   ├── database.py               # SQLite storage
│   ├── document_processor.py     # Loads text documents
│   ├── api_client.py             # REST API example
│   ├── data_analysis.py          # Pandas basics on sample data
│   └── eda.py                    # Dataset exploration
├── data/
│   ├── create_dataset.py         # Creates the training data
│   ├── documents/                # Policies and product manual
│   └── tickets/support_tickets.csv
├── images/
├── models/                       # Trained models and encoders
└── requirements.txt
```

## Limitations and Next Steps

**Current limitations**

- The training dataset is very small.
- Gemini does not read the policy documents, so replies are not based on them.
- Priority is fixed to `High` in the ticket intelligence script.
- There is no web interface, user login or automated test suite.

**Planned improvements**

- [ ] Combine both workflows into one
- [ ] Use the policy documents to ground replies (RAG)
- [ ] Predict ticket priority
- [ ] Train on a larger, realistic dataset
- [ ] Add a web API, a user interface and tests

## Author

**Abhishek Sharma**

GitHub: [@Abhishek250996](https://github.com/Abhishek250996)
