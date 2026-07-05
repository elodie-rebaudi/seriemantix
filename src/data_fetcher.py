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
        
        if (results) :
            return results[0]["id"]
    print(f"no ID for {show_name}")
    return None

def get_show_details(show_id) :
    url = f"https://api.themoviedb.org/3/tv/{show_id}?append_to_response=credits&language=en-US"
    response = requests.get(url, headers=headers)
    
    if response.status_code == 200:
        details = response.json()

        genres_str = ", ".join([g["name"] for g in details.get("genres", [])])
        creators_str = ", ".join([c["name"] for c in details.get("created_by", [])])
        actors_str = ", ".join([a["name"] for a in details.get("credits", {}).get("cast", [])[:5]])
        real_staff = [c["name"] for c in details.get("credits", {}).get("crew", []) if c.get("job") in ["Director", "Executive Producer"]]
        real_str = ", ".join(real_staff[:3])

        return {
            "Title": details.get("name"),
            "ID": show_id,
            "Rating": details.get("vote_average"),
            "Genres": genres_str,
            "Creators": creators_str,
            "Main Cast": actors_str,
            "Directors/Execs": real_str
        }
    return None

show_list = [
    "Stranger Things",
    "Once Upon A Time", 
    "Brooklyn Nine Nine",
    "Merlin"
]

my_shows_data = []

for show in show_list : 
    print(f"processing : {show}")

    show_id = lookfor(show)

    if show_id :
        details = get_show_details(show_id)
        
        if details :
            my_shows_data.append(details)

df = pd.DataFrame(my_shows_data)

df.to_csv("data/raw/my_shows.csv", index=False, encoding="utf-8")