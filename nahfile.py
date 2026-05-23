import os
import subprocess
import time
import psutil
import pyautogui
from rich import print
from rich.style import Style
import pyperclip
from subprocess import *
from advancedpythonmalware import *
from pystyle import *
import advancedpythonmalware

def check_in_file():
    try:
        def creating_file_in_exe_file():
            print(f"Переделываю с .py в .exe по директории: {directory}")
            subprocess.run(
                f"cd {directory} && pyinstaller --onefile {directory_py_file} && explorer dist",
                shell=True,
                text=True,
                capture_output=True,
                creationflags=subprocess.CREATE_NO_WINDOW
            )
        while True:
            directory = input(r"Введите директорию папки где лежит .py файл (Пример: C:\Users\Asus\Project): ")
            directory_py_file = input("Введите имя проекта.(Пример: project.py)")
            checking = os.path.exists(directory)
            if checking == True:
                print("Файл существует...")
                print("Продолжаю операцию...")
                creating_file_in_exe_file()
                break
            elif checking == False:
                print("Файла не существует по этой директории...")
                print("Повторите попытку...")
            else:
                print("Что-то пошло не так...")
                break
    except Exception as e:
        print(f"Ошибка: {e}")
def test():
    def what():
        choose = input("Прочитать файл? Y/n ")
        if choose == "y" or choose == "Y":
            with open(
                "text_bot.txt", 'r', encoding="UTF-8", errors='ignore'
            
            ) as file:
                print(file.read())
    text_user = input("Напиши что-то: ")
    with open(
        "text_bot.txt", 'a' ,encoding="UTF-8", errors='ignore'
    ) as file:
        file.write(text_user)
    what()
def ipconfig_ip():
    try:
        subprocess.run(
            "ipconfig.me | clip",
            shell=True,
            text=True,
            capture_output=True,
            creationflags=subprocess.CREATE_NO_WINDOWS
        )
        ipconf = pyperclip.paste()
        print(ipconf)
    except Exception as e:
        print(f"Ошибка: {e}")
def menu():
    try:
        print(r"""
              syntisc menu -\
                            |
             /-_____________/
             |
             | 🧬 1-remaster .py -> .exe
             | 📝 2-NOTEPAD
             | 🕶️ 3-HACKERMODE
             \ 🚪 4-EXIT""")
        chosing = input("👀?=")
        while True:
            if chosing == "1":
                check_in_file()
                break
            elif chosing == "2":
                test()
                break
            elif chosing == "3":
                ipconfig_ip()
                break
            elif chosing == "4":
                print("Выхожу...")
                break
            else:
                print("Такой опции нету, попробуйте снова...")
    except Exception as e:
        print(e)
class osnova_menue:
    def __init__(self, name, user_input):
        self.user_input = user_input
def choosing_menu_user():
    user_choose = input(r"</> ?: ")
    osnova_user_menu = osnova_menue(f"{user_choose}")

def preview_menu_osnova():
    def func_psutil():
        CPUU = psutil.cpu_count()
    Write.Print("""
                                d1.
░░░░░░░░░░░░░░░░░░░░█░░██░▄▄    d2.
░░░░░░░░░░░░░░░░░▄▄███░██░▀▀    d3.
░░░░░░░░░░░░░░░░██████░░█░▄▄▄   d4.
░░░░░░░░░░░░░░░███████░░▄▄▄░░   d5.
░░░░░░░░░░░░░░████████░█████▀   d6.
░░░░░░░░░░░░░░░██████▀▄███▀     d7.
░░░░░░░░░░░░░░░█████░▄██▀       |
░░░░█▄░░░░░░░▄█▀                |
░░░████▄░░░▄██▄▄                |
░░░█████▄▄███████▄              d
░░░▀█████▀░▀█████▀▀             d
░░░░░▄█▀                        d
░░░▄█▀                          d
░▄▀                             d
""", Colors.red_to_purple, interval=0.001)
    
preview_menu_osnova()