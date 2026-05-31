import requests, json
link = "https://api.jikan.moe/v4/"
file_path = "C:\\Users\\Lenovo\\Desktop\\AnimeWatchList.json"
try:
    with open(file_path, "r") as file:
        watchlist = json.load(file)
except FileNotFoundError:
    watchlist = []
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
        already_exists = False
        anime = anime_info[0]
        print(f"Title: {anime['title']}")
        print(f"Episodes: {anime['episodes']}")
        print(f"Score: {anime['score']}")
        print(f"Rating: {anime['rating']}")
        print(f"Status: {anime['status']}")
        print(f"Year: {anime['year']}")
        print("Genres:", ", ".join(genre['name'] for genre in anime['genres']))
        print(f"Synopsis: {anime['synopsis']}")
        save = input("Do you want to add it to the watchlist: y/n")
        if save.lower() == "y":
            for line in watchlist:
                if line['title'] == anime['title']:
                    already_exists = True
                    break
            if not already_exists:
                watchlist.append({'title':anime['title'],'episodes':anime['episodes'],'score':anime['score'],'anime_status' : anime['status'],'watch_status':'plan to watch'}) 
            else:
                print("Anime already in watchlist")
                
            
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

def watch_list():
    for i,anime in enumerate(watchlist):
        print(f"{i+1}- {anime['title']} |Score: {anime['score']} |Episodes: {anime['episodes']}|Anime_Status: {anime['anime_status']} |Watch_Status: {anime['watch_status']}")

def delete():
    name = input("Enter the anime title: ")
    for i,anime in enumerate(watchlist):
        if anime['title'].lower() == name.lower():
            watchlist.pop(i)
            break
    else:
        print("Anime not found")

def update_status():
    name = input("Enter the anime name: ")
    for anime in watchlist:
        if anime['title'].lower() == name.lower():
            choix = input("1 - Watching\n2 - Completed\n3 - Dropped\n")
            match choix:
                case "1":
                    anime['watch_status'] = 'Watching'
                case "2":
                    anime['watch_status'] = 'Completed'
                case "3":
                    anime['watch_status'] = 'Dropped'
                case _:
                    print("Invalid input")
            break
    else:
        print("Anime not found")



while True:
    print("\n1- search an anime\n2- top anime\n3- View WatchList\n4- Delete an anime from watchlist\n5- Update watch status\n6- Exit\n")
    choice = input("Enter: ")
    match choice:
        case "1":
            search_anime()
        case "2":
            top_anime()
        case "3":
            watch_list()
        case "4":
            delete()
        case "5":
            update_status()
        case "6":
            break
        case _:
            print("Invalid input")


with open(file_path, 'w') as file:
    json.dump(watchlist,file, indent=4)     