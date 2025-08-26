import os
import requests
from dotenv import load_dotenv

# .env fayldan API_KEY ni yuklash
load_dotenv()
API_KEY = os.getenv("API_KEY")

BASE_URL = "http://www.omdbapi.com/"


def get_movie(title: str):
    """
    Filmni aniq nomi bo'yicha qidiradi
    """
    url = f"{BASE_URL}?t={title}&apikey={API_KEY}"
    response = requests.get(url)

    if response.status_code != 200:
        return {"Error": "API request failed"}

    data = response.json()
    if data.get("Response") == "False":
        return {"Error": data.get("Error", "Movie not found")}

    return data


def search_movies(query: str, page: int = 1):
    """
    Kalit so'z bo'yicha filmlar ro'yxatini qidiradi
    """
    url = f"{BASE_URL}?s={query}&page={page}&apikey={API_KEY}"
    response = requests.get(url)

    if response.status_code != 200:
        return {"Error": "API request failed"}

    data = response.json()
    if data.get("Response") == "False":
        return {"Error": data.get("Error", "No results found")}

    return data.get("Search", [])




if __name__ == "__main__":
    # Namuna ishlatish
    title = "Inception"
    movie = get_movie(title)
    print("Movie details:\n", movie)

    print("\nSearch results for 'Batman':")
    results = search_movies("Batman")
    for r in results:
        print(f"- {r['Title']} ({r['Year']})")
