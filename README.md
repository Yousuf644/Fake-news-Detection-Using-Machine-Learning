# Verita AI – Fake News Detection & Claim Verification System

## Overview

Verita AI is an AI-powered fact-checking and claim verification system designed to analyze the credibility of online claims. The system combines fact-checking APIs, news retrieval, semantic similarity analysis, evidence ranking, and stance detection to determine whether a claim is supported, refuted, or unverified.

## Features

* Google Fact Check API integration
* News article retrieval using NewsAPI
* Semantic similarity-based evidence extraction
* Evidence ranking and filtering
* Stance detection (Supports, Refutes, Neutral)
* Source credibility evaluation
* Confidence scoring and verdict generation
* Explainable AI with supporting evidence display

## Workflow

1. User submits a claim.
2. Google Fact Check API is queried for existing fact-checks.
3. If a verified fact-check is found, the result is returned.
4. Otherwise, relevant news articles are retrieved using NewsAPI.
5. The system extracts the most relevant evidence sentences.
6. Semantic similarity and stance detection are applied.
7. Evidence is ranked and scored.
8. A final verdict is generated.

## Tech Stack

### Backend

* Python
* Flask

### NLP & Machine Learning

* Sentence Transformers
* Semantic Similarity Models
* Custom Stance Detection
* Evidence Ranking

### APIs

* Google Fact Check API
* NewsAPI

### Data Processing

* Newspaper3k
* Requests

## Project Structure

* `api.py` – Flask API server
* `pipeline.py` – Main verification pipeline
* `factcheck.py` – Google Fact Check integration
* `news_fetcher.py` – News retrieval module
* `stance_detection.py` – Claim-evidence stance analysis
* `semantic_similarity.py` – Similarity computation
* `verdict_engine.py` – Final verdict generation

## Installation

```bash
git clone <repository-url>
cd Fake-news-Detection-Using-Machine-Learning

pip install -r requirements.txt
```

Create a `.env` file:

```env
NEWS_API_KEY=YOUR_NEWS_API_KEY
FACT_CHECK_API_KEY=YOUR_FACT_CHECK_API_KEY
```

Run the application:

```bash
python api.py
```

## Example Output

* Likely True
* Likely False
* Unverified

Each verdict includes:

* Confidence score
* Supporting evidence
* Source information
* Stance analysis

## Future Improvements

* Multi-source fact verification
* Advanced claim matching
* Knowledge graph integration
* Real-time news monitoring
* Enhanced explainability dashboard

## Author

Mohammed Yousuf Furqan
