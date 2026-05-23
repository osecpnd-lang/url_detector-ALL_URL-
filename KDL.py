import random; import time; from pystyle import *; import qrcode; import pyttsx3

def randomizer_hiragana():
    list_eroglif = [
        "あ",
        "い",
        "う",
        "え",
        "お",
    ]
    aviable_word = list_eroglif.copy()

    while aviable_word:
        word = random.choice(aviable_word)
        aviable_word.remove(word)
        print(f"Что это за иероглиф: {word}?")
        user_otvet = input("Ответ:")
        if word == "あ" and user_otvet in ["А", "а"]:
            print("Правильно!")
            print("")
        elif word == "い" and user_otvet in ("И", "и"):
            print("Правильно!")
            print("")
        elif word == "う" and user_otvet == ["У", "у"]:
            print("Правильно!")
            print("")
        elif word == "え" and user_otvet == ["Э", "э"]:
            print("Правильно!")
            print("")
        elif word == "お" and user_otvet == ["О", "о"]:
            print("Правильно!")
            print("")
        else:
            print("Неправильно!")
            print("")

def qrcodee():
    user_QR = input("Введите ссылку на сайт: ")
    data = user_QR

    img = qrcode.make(data)
    img.save(r"D:\Other\HELPERPC\my_QR_CODE.png")
    print("qrcode Сохранён!")
def voice():
    text = input("Введите для голоса: ")
    engine = pyttsx3.init()
    engine.say(f"{text}")
    engine.runAndWait()
def choose_menu():
    print("""
          1. Hiragana Test
          2. Create QRcode
          3. Robots Voice""")
    choose = input("$:")
    if choose == "1":
        randomizer_hiragana()
    elif choose == "2":
        qrcodee()
    elif choose == "3":
        voice()
choose_menu()