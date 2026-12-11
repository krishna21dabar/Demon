import requests
import os


def get_news(category="general"):

    api_key = os.getenv("NEWS_API_KEY")

    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "country": "us",
        "category": category,
        "pageSize": 5,
        "apiKey": api_key
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if data["status"] == "ok":
            articles = data["articles"]

            return [
                {
                    "title": article["title"],
                    "source": article["source"]["name"]
                }
                for article in articles
            ]

        print("News API error:", data.get("message"))
        return []

    except requests.RequestException as error:
        print("Connection error:", error)
        return []

