# AI Onboarding Engine – Skill Gap Analysis

# Overview
This Streamlit app performs **skill-gap analysis** by comparing resumes with job descriptions.  
It extracts skills from uploaded CSV/Resume files, analyzes gaps, and provides interactive visualizations of skill distribution.

**High-level Logic:**
1. **Data Extraction**: Extract skills from resumes (PDF/DOCX/TXT) and job descriptions.  
2. **Data Cleaning**: Standardize skill names and remove duplicates.  
3. **Skill Matching**: Compare candidate skills against required JD skills.  
4. **Visualization**: Display skill distribution, gaps, and recommendations using interactive charts (Plotly).
5. 
## Setup Instructions
### 1. Clone or Download the Project
If downloading from Google Drive, unzip the folder:
  bash
unzip ai_onboarding_engine.zip
cd ai_onboarding_engine

## Dockerized Setup
docker build -t .
## run the container
docker run -p 8501:8501 ai_onboarding_engine

## Local setup
python -m venv venv
# Activate environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

## Install Dependcies
pip install -r requirements.txt

## run command
streamlit run main/main.py

## Dependencies
pandas
matplotlib
seaborn
plotly
streamlit
pdfplumber
python-docx
