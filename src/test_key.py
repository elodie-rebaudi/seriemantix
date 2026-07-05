import os 
import requests
from dotenv import load_dotenv
import pandas as pd

load_dotenv()
token = os.getenv("TMDB_TOKEN")

headers = {
    "accept": "application/json",
    "authorization": f"Bearer {token}"
}

def lookfor(show_name) :
    url = f"https://api.themoviedb.org/3/search/tv?query={show_name}&language=en-US"

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        results = data.get("results", [])

        if results: 
            first_show = results[0]
            return {
                "Title": first_show.get("name"),
                "ID": first_show.get("id"),
                "Rating": first_show.get("vote_average"),
                "Release Date": first_show.get("first_air_date")
            }
        else : 
            print(f"no result for {show_name}")
            return None
    else : 
        print(f"API error : {response.status_code}")

show_list = [
    "Stranger Things",
    "Once Upon A Time", 
    "Brooklyn Nine Nine",
    "Merlin",
    "Supernatural",
    "Bridgerton",
    "Our Flag Means Death",
    "Sherlock",
    "The Falcon And The Winter Soldier",
    "Dark",
    "9-1-1 : Lone Star",
    "Teen Wolf",
    "Shadowhunters",
    "New Girl",
    "Atypical",
    "Fleabag",
    "Hannibal",
    "Good Omens",
    "Queen Charlotte",
    "What We Do In The Shadows"
    ]

my_shows_data = []

for show in show_list : 
    print(f"searching for : {show}")
    infos = lookfor(show)
    print(infos)

    if infos : 
        my_shows_data.append(infos)

df = pd.DataFrame(my_shows_data)

# print("\n MY SHOWS :")
# print(df.to_string(index=False))

df.to_csv("data/raw/my_shows.csv", index=False, encoding="utf-8")