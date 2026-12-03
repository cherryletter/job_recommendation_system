# Job Skills Recommendation System

A web-based recommendation system that uses natural language processing (NLP) and unsupervised machine learning to recommend relevant professional skills based on a user-provided job title.

Developed as a collaborative course project for **CX 4240 at Georgia Institute of Technology**.

## Overview

The system analyzes job titles and associated skills from job market data. It uses BERT embeddings to represent job titles, HDBSCAN to identify semantically related occupations, and skill frequency analysis to recommend the ten most common skills associated with the predicted job cluster.

## System Demonstration

The following screenshot demonstrates the recommendations generated for the input **Data Analyst**.

![Job Skills Recommendation System Demo](demo.png)

## Technologies

- Python, Flask, HTML, CSS, and JavaScript
- BERT (`bert-base-uncased`)
- Hugging Face Transformers and PyTorch
- HDBSCAN clustering
- Pandas, NumPy, and Joblib

## Key Features

- Semantic representation of job titles using BERT embeddings
- Unsupervised clustering of related occupations
- Identification of commonly required professional skills
- Automated skill recommendations based on user input
- Interactive web-based user interface

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/cherryletter/job_recommendation_system.git
cd job_recommendation_system
```

### 2. Install Dependencies

```bash
pip install flask pandas numpy joblib torch transformers hdbscan scikit-learn
```

### 3. Download the Pre-trained Model

The pre-trained HDBSCAN model is distributed separately due to its file size.

Download `hdbscan_model_jobs.joblib` from the [GitHub Releases](https://github.com/cherryletter/job_recommendation_system/releases) page and place it in the root directory of the repository alongside `job_titles_cleaned_comp.csv`.

### 4. Run the Application

```bash
python CX4240back.py
```

Open http://127.0.0.1:3001 in your browser.

Enter a job title and click **Show Related Skills** to receive the recommended skills.

**Note:** The application downloads the BERT tokenizer and model from Hugging Face on first use if they are not already cached. The pre-trained HDBSCAN model may require package versions compatible with its original training environment. Only load trusted Joblib files.

## Repository Structure

```text
job_recommendation_system/
├── README.md
├── demo.png
├── CX4240_Project_Report.pdf
├── CX4240back.py
├── CX4240CLeaning Clustering & Labeling.py
├── job_titles_cleaned_comp.csv
├── hdbscan_model_jobs.joblib
└── templates/
    └── CX4240UI.html
```

The `.joblib` model must be downloaded separately from GitHub Releases.

## Project Files

| File | Description |
|---|---|
| `CX4240back.py` | Flask backend and recommendation logic |
| `CX4240CLeaning Clustering & Labeling.py` | Data preprocessing, clustering, and labeling |
| `templates/CX4240UI.html` | Web-based user interface |
| `job_titles_cleaned_comp.csv` | Processed job titles, cluster labels, and associated skills |
| `hdbscan_model_jobs.joblib` | Pre-trained HDBSCAN clustering model |
| `CX4240_Project_Report.pdf` | Detailed project report |

## Project Report

For detailed information about the methodology, model development, implementation, and experimental results, please refer to the [Final Project Report](CX4240_Project_Report.pdf).

## Acknowledgments

This project was developed by Group 5 as part of CX 4240 at the Georgia Institute of Technology.
