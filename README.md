# AI Performance Review Agent

## Description
This project is an AI-powered agent that automates employee performance reviews.

## Features
- Multi-source feedback (self, manager, peer)
- Bias detection and removal
- AI-generated summaries (OpenAI)
- Performance scoring
- Data visualization (charts)
- PDF report generation
- FastAPI backend + Streamlit frontend

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Add API key in .env

3. Run backend:
uvicorn main:app --reload

4. Run frontend:
streamlit run app.py

## Tech Stack
Python, Streamlit, FastAPI, OpenAI, ChromaDB 