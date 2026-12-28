# DataSage AI – AI Dataset Quality & Cleaning Agent

## 1. Introduction

DataSage AI is an AI-powered application that identifies data-quality issues and recommends suitable cleaning operations. It uses **Google Gemini** as its reasoning engine and Python functions as tools to inspect, clean, and validate datasets.

## 2. Objectives

- Identify missing values and duplicate records.
- Detect potential outliers.
- Find inconsistent text formatting.
- Recommend appropriate cleaning operations.
- Perform data cleaning with human approval.
- Validate cleaned datasets and generate reports.

## 3. Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- Google Gemini API

## 4. Project Architecture

The project consists of four main components:

1. **Agent:** Manages the overall agent workflow.
2. **Decision Maker:** Uses Gemini to recommend suitable tools.
3. **Tools:** Perform dataset inspection, issue detection, cleaning, and validation.
4. **Utils:** Generate dataset cleaning reports.

## 5. Agent Workflow

1. User uploads a CSV dataset.
2. Agent inspects the dataset.
3. Data-quality issues are identified.
4. Gemini analyses the issues and recommends cleaning tools.
5. User reviews and approves the recommended operations.
6. Agent executes the approved operations.
7. Agent validates the cleaned dataset.
8. User downloads the cleaned dataset and report.

## 6. Installation and Setup

**Step 1: Clone the repository**

```bash
git clone https://github.com/THARANIGHASHREE/DataSage-AI-.git
cd DataSage-AI-
```

**Step 2: Create a virtual environment**

```bash
python -m venv venv
```

**Step 3: Activate the environment (Windows)**

```bash
venv\Scripts\activate
```

**Step 4: Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 5: Configure the Gemini API**

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=gemini-2.5-flash
```

## 7. Run the Application

```bash
streamlit run app.py
```

## 8. Connection with SWE-agent

| SWE-agent | DataSage AI |
|---|---|
| Software issue | Dataset cleaning request |
| LLM | Gemini |
| Agent-computer interface | Python tools |
| Environment | Uploaded CSV |
| Actions | Inspect and clean |
| Feedback | Validation results |
| Final result | Cleaned dataset |

DataSage AI applies key SWE-agent concepts, including LLM-based reasoning, tool usage, environment interaction, and feedback-driven validation, to the domain of dataset quality management.

## 9. Future Enhancements

- Support Excel and additional file formats.
- Add graphical data-quality reports.
- Introduce advanced cleaning operations.
- Maintain cleaning history.
- Improve support for larger datasets.
