import os
import subprocess
import pyttsx3
def one():
    def two():
        print("")
        
        
    subprocess.run(
        "cd ~",
        shell=True,
        text=True,
        capture_output=True,
        creationflags=subprocess.CREATION_NO_WINDOWS,
    )
def voice():
    while True:
        engine = pyttsx3.init()
        engine.runAndWait()
        words = input("Введите текст для перевода TTC: ")
        engine.say(words)
        vibot = input("Продолжить? Y/n")
        if vibot == "y" or vibot == "Y":
            print("Окей..")
            voice()
            break
        elif vibot == "n" or vibot == "N":
            print("Выхожу..")
            break
        else:
            print("Такой функции нету..."); break
def resolution():
    print("Вы точно уверены что хотите запустить revolution?")
    object_user = input("Y/n")