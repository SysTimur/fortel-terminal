import json

from colorama import Fore, init

init()

def mkdir(tokens):
    if len(tokens) >= 2:
        name = tokens[1]

        with open("data.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        if "folders" not in data:
            data["foldera"] = []
        if name not in data["folders"]:
            data["folders"].append(name)
        else:
            print("already exists")
            return
        with open("data.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    else:
        print(Fore.RED)
        print("Error: mkdir <name>")
        print(Fore.GREEN)
