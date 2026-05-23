from g4f.client import Client
import pyttsx3
import pystyle
from pystyle import *
import platform
import os

def clear_windows():
    try:
        if platform.system().lower() == "windows":
            os.system('cls')
        else:
            os.system('clear')
    except Exception as e:
        print(f"Ошибка: {e}")

def DeepSeekAI():
    client = Client()
    
    models = ["deepseek-v3", "deepseek-chat", "gpt-3.5-turbo"]
    
    print("Бот запущен. Пиши 'выход' для завершения.\n")
    
    while True:
        user_text_only_bot = input("Ты: ")
        
        if user_text_only_bot.lower() in ["выход", "exit", "quit"]:
            print("Пока!")
            break
            
        bot_answer = None
        for model in models:
            try:
                response = client.chat.completions.create(
                    model=model,
                    messages=[{"role": "user", "content": user_text_only_bot}],
                )
                bot_answer = response.choices[0].message.content
                break
            except Exception as e:
                continue
                
        if bot_answer is None:
            print("❌ Все модели недоступны. Попробуй позже.\n")
            continue
            
        print(f"Бот: {bot_answer}\n")
        
        try:
            engine = pyttsx3.init()
            engine.say(bot_answer)
            engine.runAndWait()
        except Exception as e:
            pass

def menu():
    clear_windows()
    Write.Print(r"""
   w      db    888   .d88b       8      w   
  dPYb    8     8P    8d8b. .d88 w8ww    88b. .d8b. w8ww 
 dPwwYb   8     8b    8P Y8 8  8  8      8  8 8' .8  8   
dP    Yb 888    `Y88P 8   8 `Y88  Y8P    88P' `Y8P'  Y8P 
                                                         
                
                1. Запуск AI Bot (DeepSeek)
                2. Выход...""", Colors.blue_to_cyan, interval=0.005)
    print("")
    user_choose = input("E2: ")
    if user_choose == "1":
        clear_windows()
        DeepSeekAI()
    elif user_choose == "2":
        print("Пока!")
    else:
        print("Такой функции нету..")
        input("Нажми Enter для продолжения...")
        menu()

menu()