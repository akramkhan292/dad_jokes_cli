import requests
from colorama import Fore, Style, init

init(autoreset=True)
keyword = input("Search Jokes: \n")

url = "https://icanhazdadjoke.com/search?term=" + keyword

headers = {"Accept": "application/json"}

while True:  # Get 3 jokes

    response = requests.get(url, headers=headers)
    data = response.json()
    results = data["results"]
    if not results:
        print(Fore.RED + "No jokes found for '{keyword}'." + Style.RESET_ALL)
        break
    else:
        #print(response.json())
        print(Fore.GREEN + f"\nFound {len(results)} jokes for '{keyword}':\n" + Style.RESET_ALL)
        for joke in results[:5]:
            print("\n" + Fore.YELLOW + joke["joke"] + Style.RESET_ALL + "\n")

        print(Fore.CYAN + "Press Enter to continue... q to quit.")
        if input().strip().lower() == 'q':
            print(Fore.GREEN + "That's all for now! Hope you enjoyed the jokes!")
            break
    
# Wait for user input before fetching the next joke