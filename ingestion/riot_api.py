import os
import requests
from dotenv import load_dotenv

# loads environment variables from .env
load_dotenv()

# retrieves riot api key
api_key = os.getenv("RIOT_API_KEY")

if not api_key:
    raise RuntimeError("RIOT_API_KEY is not in .env")

# get player's riot id
game_name = input("Riot game name: ")
tag_line = input("Riot tag line (no #): ")

# build riot account api endpoint
url = (
    "https://americas.api.riotgames.com"
    "/riot/account/v1/accounts/by-riot-id/"
    f"{game_name}/{tag_line}"
)

# send GET request to riot api
response = requests.get(
    url,
    headers = {"X-Riot-Token": api_key},
    timeout = 15
)

# stop if api returns http error
response.raise_for_status()

# convert json response to python dictionary
account = response.json()

# display account information
print("Game name:", account["gameName"])
print("Tagline:", account["tagLine"])
print("PUUID:", account["puuid"])

# retrieve x most recent matches for specific player
match_url = (
    "https://americas.api.riotgames.com"
    "/lol/match/v5/matches/by-puuid/"
    f"{account['puuid']}/ids"
)

match_response = requests.get(
    match_url,
    headers={"X-Riot-Token": api_key},
    params={"start": 0, "count": 5}, # using 5 here to start, this is "x"
    timeout=15,
)

print("Match API status:", match_response.status_code)

# error handling
match_response.raise_for_status()

match_ids = match_response.json()

# prints x recent match ids
print("\nRecent match IDs:")
for match_id in match_ids:
    print(match_id)

# get match 1 details
if not match_ids:
    raise RuntimeError("No matches found for this player!")

match_id = match_ids[0]

details_url = (
    "https://americas.api.riotgames.com"
    f"/lol/match/v5/matches/{match_id}"
)

details_response = requests.get(
    details_url,
    headers = {"X-Riot-Token": api_key},
    timeout = 15
)

details_response.raise_for_status()

match_data = details_response.json()

# print select match fields
print("\nMatch details:")
print("Match ID:", match_data["metadata"]["matchId"])
print("Game mode:", match_data["info"]["gameMode"])
print("Duration:", match_data["info"]["gameDuration"])
print("Participants:", len(match_data["info"]["participants"]))