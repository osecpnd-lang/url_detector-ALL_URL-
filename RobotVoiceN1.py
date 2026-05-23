import pyttsx3; import qrcode; from rich.console import *; import pystyle; from pystyle import *; import random

console = Console()

def voice():
    say = input("Введите текст для голоса: ")
    engine = pyttsx3.init(); engine.say(f"{say}")
    engine.runAndWait()
def robot_welcomer():
    engine = pyttsx3.init()
    robots_nabor = [
        "Добро пожаловать, создатель!",
        "Рад вновь тебя видеть! Создатель!",
        "Приветствую! Как прошёл день? Отлично?",
        "Вечер добрый! Всё к вашим услугам."
    ]
    for hello in robots_nabor():
        
    engine.say(f"{hello}")
    engine.runAndWait()
def choose_menu():
    robot_welcomer()
    Write.Print("Выберите функцию:", Colors.purple_to_blue, interval=0.05)
    print("")
    Write.Print("0. Выход", Colors.purple_to_blue, interval=0.05)
    print("")
    Write.Print("1. Текст в голос", Colors.purple_to_blue, interval=0.05)
    print("")
    choosing = input("")
    if choosing == "1":
        voice()
    elif choosing == "0":
        Write.Print("Выхожу...", Colors.red_to_black, interval=0.05)
        exit()
    else:
        Write.Print("Такой функции пока нету :/", Colors.red_to_black, interval=0.05)
choose_menu()