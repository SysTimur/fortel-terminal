import psutil
import os
import json

def init():

    #create data.json if not exists
    FILE = "data.json"

    if not os.path.exists(FILE):
        with open(FILE, "w", encoding="utf-8") as f:
            json.dump({}, f)
    print("\nInitialization complete.\n")

    # Logo
    print(" ______         _       _   _______                  _             _ ")
    print("|  ____|       | |     | | |__   __|                (_)           | |")
    print("| |__ ___  _ __| |_ ___| |    | | ___ _ __ _ __ ___  _ _ __   __ _| |")
    print("|  __/ _ \\| '__| __/ _ \\ |    | |/ _ \\ '__| '_ ` _ \\| | '_ \\ / _` | |")
    print("| | | (_) | |  | ||  __/ |    | |  __/ |  | | | | | | | | | | (_| | |")
    print("|_|  \\___/|_|   \\__\\___|_|    |_|\\___|_|  |_| |_| |_|_|_| |_|\\__,_|_|")

    # CPU                                                                  
    print("\nCPU cores :", psutil.cpu_count())        
    print("CPU usage :", psutil.cpu_percent(interval=1), "%")         

    # RAM(total, used)
    ram = psutil.virtual_memory()
    print("RAM total : ", round(ram.total / 1024**3, 2), "GB")  
    print("RAM used  : ", round(ram.used / 1024**3, 2), "GB")                                               

    # disk(total, used)
    disk = psutil.disk_usage('/')
    print("Disk total: ", round(disk.total / 1024**3, 2), "GB")
    print("Disk used :", round(disk.used / 1024**3, 2), "GB")

    print("\nWelcome to Fortel Terminal 1.0v")
    print("For more information go to GitHub(https://github.com/SysTimur/fortel-terminal.git)\n")
