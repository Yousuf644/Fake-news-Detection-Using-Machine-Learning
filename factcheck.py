import requests
from config import FACT_CHECK_API_KEY

FACT_CHECK_URL = "https://factchecktools.googleapis.com/v1alpha1/claims:search"

def check_fact(claim: str):
    params = {
        "query": claim,
        "key": FACT_CHECK_API_KEY,
        "languageCode": "en"
    }

    response = requests.get(
        FACT_CHECK_URL,
        params=params,
        timeout=10
    )
    def get_factcheck_verdict(claim: str):
     result = check_fact(claim)

     claims = result.get("claims", [])

    if not claim:
        return None

    review = claim[0].get("claimReview", [])

    if not review:
        return None

    return {
        "claim": claim[0].get("text"),
        "publisher": review[0].get("publisher", {}).get("name"),
        "rating": review[0].get("textualRating"),
        "title": review[0].get("title"),
        "url": review[0].get("url")
    }

    response.raise_for_status()

    return response.json()