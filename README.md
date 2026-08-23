# Customer Data ETL Pipeline

An automated Data Engineering pipeline that extracts raw customer dataset files, applies cleaning and metric transformations using Pandas, containerizes the workflow with Docker, and provides Kubernetes deployment manifests for scalable execution.

## Tech Stack
* **Language:** Python 3.10 (Pandas)
* **Containerization:** Docker
* **Orchestration:** Kubernetes (Deployment Spec)
* **CI/CD:** GitHub Actions

## Architecture & Workflow
1. **Extract:** Reads customer records from `data/raw/`.
2. **Transform:** Standardizes column schemas, handles missing fields, removes duplicates, and computes revenue-to-spend ratios.
3. **Load:** Outputs clean analytical datasets to `data/processed/`.

## How to Run

### 1. Local Python Execution
```bash
pip install -r requirements.txt
python etl_pipeline.py
