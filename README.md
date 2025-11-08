# PDF Credit Card Statement Parser

* **Submitted by:** Raj Nandurkar
* **Assignment:** Build a PDF parser to extract 5 key data points from 5 different credit card issuers.

---

## 🚀 Features

* **5 Issuers Supported:** Successfully parses statements from:
    * Chase
    * Citibank
    * Bank of America
    * American Express
    * Barclays
* **Dynamic Data Extraction:** Extracts 5 relevant data points from each statement, handling the different layouts and data types.
* **Smart Routing:** A central "dispatcher" automatically identifies the PDF type (e.g., "Chase", "Amex") by looking for keywords and uses the correct, specialized parser.
* **Extensible Design:** Built with separate functions for each bank, making it easy to add new parsers in the future.

---

## 🛠️ Tech Stack

* **Python 3**
* **pdfplumber:** For robust PDF text and table extraction.
* **re (Regular Expressions):** Used for finding and extracting specific data patterns from the raw text.

---

## ⚙️ How to Run the Project

**1. Setup the Environment:**

First, set up a virtual environment and install the required libraries.

```bash
# Create a virtual environment
python -m venv venv

# Activate it (Windows/Git Bash)
source venv/Scripts/activate

# Install libraries
pip install -r requirements.txt

# Run following commands in bash:
# Example for Chase
python main.py sample_statements/chase.pdf

# Example for Barclays
python main.py sample_statements/barclays.pdf

# Example for Amex
python main.py sample_statements/amex.pdf

# Example for Citi
python main.py sample_statements/citi.pdf

# Example for Bank of America
python main.py sample_statements/bofa.pdf