# 🔄 Fashion E-Commerce ETL Data Pipeline

An automated, modular **Extract, Transform, Load (ETL)** data engineering pipeline built in Python to scrape fashion catalog listings, clean and standardize product records, and load structured outputs into both local CSV storage and **Google Sheets**, backed by a `pytest` unit test suite (**72% test coverage**).

---

## 📖 Overview

E-commerce catalog data collected from web sources frequently contains placeholder titles, malformed ratings, duplicate entries, and inconsistent currency units.

This project implements a fault-tolerant, three-stage ETL workflow:

1. **Extract (`utils/extract.py`):** Scrapes product listings across up to **50 paginated web pages** from [Fashion Studio](https://fashion-studio.dicoding.dev) using `requests` and `BeautifulSoup4`, filtering out invalid entries (`"Unknown Product"`, `"Invalid"` ratings) and attaching ISO-8601 extraction timestamps.

2. **Transform (`utils/transform.py`):** Deduplicates records across core product attributes, converts product prices from **USD to IDR** (`1 USD = 16,000 IDR`), enforces strict numeric/string data types, trims whitespace, and drops incomplete rows.

3. **Load (`utils/load.py`):** Exports cleaned data simultaneously to a UTF-8 CSV file (`products.csv`) and a cloud-hosted **Google Sheets** workbook via the `gspread` API using Google Service Account authentication.

---

## 🏗️ ETL Architecture

```text
       Web Catalog Source (50 Pages — Fashion Studio)
                             │
                             ▼
             [1. EXTRACT — utils/extract.py]
              • HTTP Requests + BeautifulSoup Parsing
              • Invalid Record Filtering
              • ISO-8601 Timestamping
                             │
                             ▼
           [2. TRANSFORM — utils/transform.py]
              • Multi-Column Deduplication
              • Currency Conversion (USD → IDR @ 16,000)
              • Schema Enforcement
              • Null Removal
                             │
                ┌────────────┴────────────┐
                │                         │
                ▼                         ▼
      [3a. LOAD — Local CSV]   [3b. LOAD — Google Sheets]
          products.csv            Google Sheets API
                                      (gspread)
```

---

## 📂 Repository Structure

```text
fashion-etl-data-pipeline/
├── test/
│   ├── test_extract.py     # Unit tests for web scraping and HTML parsing
│   ├── test_transform.py   # Unit tests for deduplication, conversion and schema
│   └── test_load.py        # Unit tests for CSV and mocked Google Sheets uploads
│
├── utils/
│   ├── extract.py          # Multi-page web scraper and raw record parser
│   ├── transform.py        # Data cleaning, type casting and currency normalization
│   └── load.py             # Dual-target loaders (CSV and Google Sheets API)
│
├── .gitignore              # Excludes credentials, cache and coverage reports
├── main.py                 # ETL pipeline orchestrator
├── products.csv            # Sample cleaned output dataset
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

---

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Web Scraping | Requests, BeautifulSoup4 |
| Data Processing | Pandas |
| Cloud Storage Integration | gspread |
| Authentication | Google Auth |
| Cloud Platform | Google Sheets & Drive APIs |
| Testing Framework | Pytest |
| Test Coverage | Pytest-Cov |
| Test Coverage Score | 72% |

---

## 📊 Data Schema (Transformed Output)

| Column | Data Type | Description |
|---|---|---|
| `title` | String | Cleaned product title (excluding "Unknown Product" entries) |
| `price` | Float | Product price converted from USD to Indonesian Rupiah (IDR) |
| `rating` | Float | Validated customer rating on a 1.0–5.0 scale |
| `colors` | Integer | Number of available color variants |
| `size` | String | Apparel size label (e.g., S, M, L, XL, XXL) |
| `gender` | String | Target demographic segment (Men, Women, Unisex) |
| `timestamp` | String | ISO-8601 extraction timestamp |

---

## ✨ Key Features

- Automated multi-page web scraping.
- Modular Extract, Transform, and Load architecture.
- Invalid and incomplete record filtering.
- Multi-column duplicate detection and removal.
- USD to IDR currency conversion.
- Data type validation and schema enforcement.
- Dual-destination data export.
- Google Sheets API integration.
- Google Service Account authentication.
- Automated unit testing with Pytest.
- 72% test coverage.

---

## 🚀 How to Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/apriliaaamelani/fashion-etl-data-pipeline.git
cd fashion-etl-data-pipeline
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Google Sheets Credentials

*Optional for Google Sheets export.*

Place your Google Cloud Service Account JSON key in the project root as `credentials.json` (ignored by Git), or set the environment variable.

**Windows PowerShell:**

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
```

**Linux / macOS:**

```bash
export GOOGLE_APPLICATION_CREDENTIALS="path/to/your/credentials.json"
```

Share the target Google Sheet with the Service Account email address and grant **Editor** access.

> **Security Note:** Never commit your Google Service Account credentials to a public repository.

### 4. Run the ETL Pipeline

```bash
python main.py
```

### 5. Run Unit Tests and Coverage Check

```bash
pytest --cov=utils
```

---

## 🧪 Testing and Quality Assurance

The project includes automated unit tests to validate each stage of the ETL pipeline.

| Test Module | Test Scope |
|---|---|
| `test_extract.py` | Web scraping, HTML parsing, and invalid record filtering |
| `test_transform.py` | Deduplication, currency conversion, and schema validation |
| `test_load.py` | CSV export and mocked Google Sheets uploads |

**Current test coverage: 72%**

---

## 📤 Output Destinations

### 1. Local CSV Storage

Cleaned and structured product records are exported to:

```text
products.csv
```

### 2. Google Sheets

Transformed product records are uploaded to Google Sheets through the `gspread` API using Google Service Account authentication.

---

## 👩‍💻 Author

**Aprilia Melani** — AI & Machine Learning Engineer