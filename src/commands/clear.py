import  os

# this its for clear terminal

def clear():
    os.system("cls" if os.name == "nt" else "clear")
