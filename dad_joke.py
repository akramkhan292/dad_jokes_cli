import requests
import os
import time
from colorama import Fore, Style, init

init(autoreset=True)
base_url = "https://icanhazdadjoke.com/"
headers = {"Accept": "application/json"}

def clear_screen():
    """Clears the terminal screen based on the operating system."""
    # For Windows
    if os.name == 'nt':
        _ = os.system('cls')
    # For macOS and Linux
    else:
        _ = os.system('clear')

clear_screen()

def randon_jokes():
    response = requests.get(base_url, headers=headers)
    data = response.json()
    print("\n" + Fore.YELLOW + data["joke"] + Style.RESET_ALL + "\n")
        
def search_jokes(keyword):
    search_url = base_url + "search?term=" + keyword
    response = requests.get(search_url, headers=headers)
    data = response.json()
    results = data["results"]
    if not results:
        print(Fore.RED + f"No jokes found for '{keyword}'." + Style.RESET_ALL)
    else:
        #print(response.json())
        print(Fore.GREEN + f"\nFound {len(results)} jokes for '{keyword}':\n" + Style.RESET_ALL)
        for joke in results[:5]:
            print("\n" + Fore.YELLOW + joke["joke"] + Style.RESET_ALL + "\n")
            
while True:
    print(Fore.CYAN + "\n Dad Joke Menu \n")
    print("1. Randon Jokes")
    print("2. Search jokes")
    print("q. Quit"+ Style.RESET_ALL)
    
    choice = input("Choose an option: ").strip().lower()
    
    clear_screen()
    
    if choice == "1":
        randon_jokes()
    elif choice == "2":
        keyword = input("Search Jokes: \n").strip()
        if keyword:
            search_jokes(keyword)
        else:
            print(Fore.RED + "Keyword cannot be empty." + Style.RESET_ALL)
    elif choice == "q":
        print(Fore.GREEN + "Alright, no more Jokes! Bye.")
        break
    else:
        print(Fore.RED + "Invalid choice, try again.")
    input(Fore.YELLOW + "\nPress any key to continue\n" + Style.RESET_ALL)
    
    clear_screen()
clear_screen()



    
# Wait for user input before fetching the next joke