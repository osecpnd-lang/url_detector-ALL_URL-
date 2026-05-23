import random

def stolb():
    while True:
        a = random.randint(1, 11)
        b = random.randint(1, 11)

        ansever = input(f"{a} * {b} = ")

        if ansever == "exit":
            print("Bye")
            break
        if int(ansever) == a * b:
            print("Верно!")
        else:
            print(f"Неверно! Правильный ответ: {a * b}")
