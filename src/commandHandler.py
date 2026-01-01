# inputs commands

import os
import json
from tkinter.filedialog import Directory

from colorama import Fore, Back, init
from commands.calc import calc_mode
from commands.clear import clear
from commands.help import help
from commands.mkdir import mkdir

FILE = "data.json"

init()

print(Fore.CYAN)

# Command handler(hello, exit, calc, clear, help)

def commandHandler():
    while 1:
        directory = "cmd> "
        cmd = input(Fore.GREEN + directory).strip().lower()

        tokens = cmd.split()    
        
        if cmd == "hello":
            print("hello, World!")
        elif cmd == "exit":
            print(Fore.YELLOW)
            print("Exiting...")
            break
        elif cmd == "calc":
            calc_mode()
        elif cmd == "clear":
            clear()
        elif cmd == "help":
            help()
        elif cmd == "info":
            print("Version: 1.0.1\nAuthor: Timur\nDescription: A simple command line tool.")
        elif tokens[0] == "mkdir":
            mkdir(tokens)
        elif tokens[0] == "cd":

        elif cmd == "":
            continue
        else:  
            print(Fore.RED)
            print(f"fatal command {cmd}, not found!")
            print(Fore.GREEN) 
