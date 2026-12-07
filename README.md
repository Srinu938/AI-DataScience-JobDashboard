
# AI & Data Science Job Market Dashboard

## Project Overview

This project analyzes real job postings in Artificial
Intelligence, Machine Learning and Data Science.
It provides an interactive dashboard to compare job
opportunities and identify frequently mentioned
technical skills across different job roles.

## Project Objectives

- Collect real job postings using public APIs.
- Clean and categorize job market data.
- Compare job posting counts across six roles.
- Identify the top three technical skills for each role.
- Develop an interactive dashboard using Streamlit.

## Technologies Used

- Python
- Pandas
- Streamlit
- Plotly
- BeautifulSoup
- Regular Expressions
- REST APIs
- Google Colab
- GitHub

## Data Sources

- Arbeitnow Job Board API
- Remotive Remote Jobs API

## Dataset Summary

| Job Role | Job Postings |
|---|---:|
| Machine Learning Engineer | 30 |
| AI Engineer | 25 |
| Data Engineer | 23 |
| Data Scientist | 22 |
| Data Analyst | 10 |
| MLOps Engineer | 1 |
| Total | 111 |

## Dashboard Features

- Job posting count comparison
- Interactive bar and pie charts
- Top three technical skills for each role
- Job role, location and source filters
- Job title and company search
- Clickable job posting links
- Filtered CSV download

## Project Structure

- app.py: Streamlit dashboard application
- jobs.csv: Cleaned job dataset
- top_skills.csv: Technical skills summary
- requirements.txt: Python dependencies
- comparison_report.md: Job market analysis
- screenshots/: Dashboard screenshots

## Installation

Install the required dependencies:

    pip install -r requirements.txt

Run the application:

    streamlit run app.py

## Limitations

- The dataset represents a collected snapshot.
- Job availability is not independently verified.
- Most postings are collected from Arbeitnow.
- Skill extraction uses keyword-based matching.
- Small sample sizes may affect the comparison.
- Results do not represent the entire job market.

## Conclusion

The dashboard provides a practical way to compare
AI and Data Science job postings and understand
frequently mentioned technical skills.

## Author

Srinivas
