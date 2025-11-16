# inputs commands

from colorama import Fore, Back, init
from commands.calc import calc_mode
from commands.clear import clear
from commands.help import help

init()

print(Fore.CYAN)

# Command handler(hello, exit, calc, clear, help)

def commandHandler():
    while 1:
        cmd = input(Fore.GREEN + "cmd> ").strip().lower()
        
        if cmd == "hello":
            print("hello, World!")
        elif cmd == "exit":
            break
        elif cmd == "calc":
            calc_mode()
        elif cmd == "clear":
            clear()
        elif cmd == "help":
            help()
        elif cmd == "":
            continue
        else: # 
            print(Fore.RED)
            print(f"fatal command {cmd}, not found!")
            print(Fore.GREEN) 
