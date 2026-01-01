import json

from colorama import Fore, init

init()

def cd(tokens):
    if len(tokens) >= 2:
        name = tokens[1]

        with open("data.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        if data["folders"] and name in data["folders"]::

    else:
        print(Fore.RED)
        print("Error: cd <name>")
        print(Fore.GREEN)
