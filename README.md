# DeterministicAgent

`deterministicAgent` is a Python-based automation script designed specifically for the **Adamas University Student Portal**. It utilizes a deterministic logic flow to navigate the portal, ensuring reliable interaction with student records and academic data.

### ⚠️ Disclaimer
This script is strictly configured for the Adamas University Student Portal. Due to its deterministic nature, it relies on specific element selectors unique to this portal and will not work on other websites.

---

### 📺 Video Demo
https://drive.google.com/file/d/1n8fJNRiCvpT8705h0K7pxNlHdxs7Ykib/view?usp=sharing

---

## Prerequisites

* **Python 3.8 or higher**
* **pip** (Python package installer)

---

## 🧰 Tech Stack

* Python 3.10+
* Playwright
* Async / Sync automation scripts

---

## 📁 Project Structure

```
DeterministicAgent/
│
├── src/
│   ├── deterministicAgent.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Follow these steps to set up the environment and install Playwright on your system.

### 1. Clone the Repository
```bash
git clone https://github.com/priyamghorui/deterministicAgent.git
cd deterministicAgent
```

### 2. Install Python Dependencies
Install the required packages listed in the `requirements.txt` file:
```bash
pip install -r requirements.txt
```

### 3. Install Playwright Browsers
Unlike standard libraries, Playwright requires its own browser binaries to run. Install them by running:
```bash
playwright install
```
*Note: This command downloads the necessary versions of Chromium, Firefox, and WebKit.*

---

## Usage

### 1. Configuration
Open the main Python file (e.g., `deterministicAgent.py`) and locate the credential variables. Replace the placeholders with your university details:

```python
# Configuration within the script
USERNAME = "your_roll_number"
PASSWORD = "your_password"
```

### 2. Running the Agent
Run the script directly using Python:
```bash
python src/deterministicAgent.py
```

---

## Repository Files

### `requirements.txt`
Ensure your repository contains a `requirements.txt` file with the following content to manage dependencies:

```text
playwright==1.42.0
pytest-playwright==0.4.4
```

---

## Troubleshooting

- **System Permissions:** If `playwright install` fails, you may need to run it with administrator/sudo privileges or ensure your PATH is correctly set.
- **Dependency Issues:** If you encounter errors regarding missing modules, try upgrading pip using `python -m pip install --upgrade pip` before installing the requirements.

