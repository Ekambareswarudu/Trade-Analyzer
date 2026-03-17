import requests
import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def fetch_data(sector: str):

    query = f"{sector} India"

    url = f"https://newsapi.org/v2/everything?q={query}&language=en&sortBy=publishedAt&apiKey={NEWS_API_KEY}"

    response = requests.get(url)
    data = response.json()

    articles = data.get("articles", [])[:10]

    cleaned_articles = []

    for article in articles:
        title = article.get("title", "")
        description = article.get("description", "")

        text = f"{title} {description}".lower()

        # 🔥 FILTER: must contain sector keyword
        if sector.lower() not in text:
            continue

        # 🔥 FILTER: avoid unrelated industries
        unwanted_keywords = ["sports", "movie", "celebrity", "politics"]

        if any(word in text for word in unwanted_keywords):
            continue

        cleaned_articles.append(f"{title}. {description}")

    if not cleaned_articles:
        return f"No strong relevant news found for {sector}"

    return "\n".join(cleaned_articles[:5])