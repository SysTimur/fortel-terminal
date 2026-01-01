# Fortel Terminal 1.0.1v Alpha!

Fortel Terminal is a lightweight custom command-line environment written in **Python**.  
It includes a set of built-in commands such as a calculator, system information display, screen clearing, and more.

![Fortel Terminal Screenshot](image.png "Fortel Terminal")

This project is designed as a simple terminal emulator for learning, experimenting, and building your own tools.

---

## ✨ Features

- `hello` — prints **Hello, World!**
- `calc` — opens calculator mode (powered by NumExpr)
- `clear` — clears the terminal screen
- `help` — displays all available commands
- `exit` — exits the terminal

System information is displayed on startup (CPU, RAM, Disk).

---

## 🚀 How to Run

1. Clone Git repo:

    ```bash
    git clone https://github.com/SysTimur/fortel-terminal.git
    cd fortel-terminal/src
    ```

2. Install dependencies:

    ```bash
    pip install psutil numexpr colorama
    ```

3. Start the terminal:

    ```bash
    python main.py
    ```

---

## 🛠 Technologies Used

- Python 3
- psutil — system information
- numexpr — math expression evaluation
- colorama — colored terminal output

---

## 🔥 Planned Improvements

- Improve the command handler (better parsing and error handling)
- Add text saving to files
- Implement configuration via a config file
- Create a simple virtual file system
