import requests
link = "https://api.jikan.moe/v4/"

def get_anime_info(name):
    url = f"{link}anime?q={name}&limit=1"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        print(f"Failed to retrieve data {response.status_code}")
def search_anime():
    name = input("Search for anime: ")
    anime_info = get_anime_info(name)['data']
    if anime_info:
        anime = anime_info[0]
        print(f"Title: {anime['title']}")
        print(f"Episodes: {anime['episodes']}")
        print(f"Score: {anime['score']}")
        print(f"Rating: {anime['rating']}")
        print(f"Status: {anime['status']}")
        print(f"Year: {anime['year']}")
        print("Genres:", ", ".join(genre['name'] for genre in anime['genres']))
        print(f"Synopsis: {anime['synopsis']}")
    else:
        print("No results found")

    
def top_anime():
    url = f"{link}top/anime"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()['data']
        
        for i,line in enumerate(data):
            if i < 10:
                print(f"{i+1}- {line['title']}")
            else:
                break
    else:
        print(f"Failed to retrieve data {response.status_code}")


while True:
    print("\n1- search an anime\n2- top anime\n3- Exit\n")
    choice = input("Enter: ")
    match choice:
        case "1":
            search_anime()
        case "2":
            top_anime()
        case "3":
            break
        case _:
            print("Invalid input")

            