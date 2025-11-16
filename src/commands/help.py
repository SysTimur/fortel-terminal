from colorama import Fore, init

init ()

# List of all commands with description

def help():
    print(Fore.CYAN + "\n=== Fortel Terminal Help ===" + Fore.GREEN)
    print(Fore.YELLOW + "calc       " + Fore.GREEN + ": enter calculation mode. Example: 2 + 2")
    print(Fore.YELLOW + "clear      " + Fore.GREEN + ": clear the terminal screen")
    print(Fore.YELLOW + "exit       " + Fore.GREEN + ": exit the terminal")
    print(Fore.YELLOW + "hello      " + Fore.GREEN + ": test command, prints 'Hello, World!'")
    print(Fore.YELLOW + "help       " + Fore.GREEN + ": show this help message", end="\n") 
