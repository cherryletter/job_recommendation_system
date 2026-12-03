# Job Skills Recommendation System

A web-based recommendation system that utilizes natural language processing (NLP) and unsupervised machine learning to identify relationships between job titles and professional skills.

Developed as a collaborative course project for **CX 4240 at the Georgia Institute of Technology**.

## Overview

The system analyzes job market data to identify relationships between occupations and their associated professional skills. It utilizes BERT embeddings to capture semantic similarities between job titles and HDBSCAN clustering to identify related occupations.

The project explores how machine learning and natural language processing can support career exploration, skill development, and data-driven job recommendations through an interactive web interface.

## System Demonstration

The following screenshot demonstrates the skill recommendations generated for the input **Data Analyst**, as presented in the final project report.

![Job Skills Recommendation System Demo](demo.png)

## Technologies

- Python
- BERT (Bidirectional Encoder Representations from Transformers)
- Natural Language Processing (NLP)
- HDBSCAN clustering
- Hugging Face Transformers
- PyTorch
- Scikit-learn
- Pandas and NumPy
- Joblib
- Flask
- HTML, CSS, and JavaScript

## Key Features

- Job market data preprocessing and analysis
- Semantic representation of job titles using BERT embeddings
- Unsupervised clustering of related occupations
- Identification of commonly required professional skills
- Machine learning-based recommendations
- Interactive web-based user interface

## Methodology

1. **Data Preprocessing:** Clean and standardize job titles and associated professional skills.
2. **Semantic Embedding:** Generate numerical representations of job titles using BERT.
3. **Clustering:** Apply HDBSCAN to identify groups of semantically similar occupations.
4. **Skill Analysis:** Analyze frequently occurring skills within occupational clusters.
5. **Recommendation:** Generate recommendations based on user input and identified relationships.
6. **User Interface:** Present recommendations through a Flask-based web application.

## Repository Structure

```text
job_recommendation_system/
├── templates/
│   └── CX4240UI.html
├── CX4240back.py
├── CX4240CLeaning Clustering & Labeling.py
├── CX4240_Project_Report.pdf
├── Job Recommendation.pptx
├── JobsSkills.jpg
├── job_titles_cleaned_comp.csv
├── demo.png
└── README.md
```

## Project Files

| File | Description |
|---|---|
| `CX4240back.py` | Flask backend and recommendation interface |
| `CX4240CLeaning Clustering & Labeling.py` | Data preprocessing, semantic embedding, clustering, and labeling |
| `templates/CX4240UI.html` | Web-based user interface |
| `job_titles_cleaned_comp.csv` | Processed job market dataset |
| `JobsSkills.jpg` | Image asset used in the original user interface |
| `demo.png` | Application demonstration screenshot |
| `CX4240_Project_Report.pdf` | Final project report |
| `Job Recommendation.pptx` | Project presentation |

## Pre-trained Model

Due to its file size, the pre-trained HDBSCAN model is distributed separately through GitHub Releases.

**Model:** `hdbscan_model_jobs.joblib`

[Download the Pre-trained Model](https://github.com/cherryletter/job_recommendation_system/releases)

After downloading, place the model in the root directory of the project.

## Project Documentation

- [Final Project Report](CX4240_Project_Report.pdf)
- [Project Presentation](Job%20Recommendation.pptx)
- [Pre-trained HDBSCAN Model](https://github.com/cherryletter/job_recommendation_system/releases)

## Project Status

This repository serves as an archive of the original academic project, including its source code, processed data, trained model, technical documentation, and application demonstration.

Additional configuration and compatible dependency versions may be required to reproduce the original application.

## Acknowledgments

Developed by Group 5 as part of CX 4240 at the Georgia Institute of Technology.
