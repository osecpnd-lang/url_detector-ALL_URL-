"""
ДЕМОНСТРАЦИОННЫЙ ПРИМЕР ВИНЛОКЕРА (ТОЛЬКО ДЛЯ ОБУЧЕНИЯ!)
Этот код создаёт окно, которое перекрывает экран и демонстрирует
базовые принципы работы вредоносных блокировщиков.

ДЛЯ ЗАПУСКА ТОЛЬКО В ИЗОЛИРОВАННОЙ ВИРТУАЛЬНОЙ МАШИНЕ!
"""

import tkinter as tk
import ctypes
import sys
import os

# Функция для отключения безопасных комбинаций (только демонстрация)
def disable_safety_keys():
    """Блокировка стандартных комбинаций Windows (в учебных целях)"""
    try:
        # Отключаем Sticky Keys (залипание клавиш)
        ctypes.windll.user32.SystemParametersInfoW(0x005B, 0, True, 0)
        
        # Блокируем Alt+Tab, Ctrl+Alt+Del (имитация)
        # В реальности требует низкоуровневых хуков, здесь упрощено
        print("[!] Безопасные комбинации клавиш заблокированы (демо)")
        return True
    except Exception as e:
        print(f"Ошибка блокировки: {e}")
        return False


class DemoWindowLocker:
    """Класс демонстрационного винлокера для образовательных целей"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.locked = True
        
        # Настройка окна
        self.root.title("ВНИМАНИЕ! Система заблокирована")
        self.root.attributes('-fullscreen', True)      # На весь экран
        self.root.attributes('-topmost', True)          # Поверх всех окон
        self.root.attributes('-disabled', True)         # Блокировка взаимодействия с другими окнами
        
        # Цвета (использую яркие, как это делают злоумышленники)
        self.bg_color = "#8B0000"    # Тёмно-красный фон
        self.text_color = "#FFFFFF"   # Белый текст
        
        self.root.configure(bg=self.bg_color)
        
        # Перехват попыток закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.block_close)
        
        # Запуск обновления состояния
        self.update_lock()
        
    def block_close(self):
        """Блокировка закрытия окна"""
        print("[!] Попытка закрытия окна заблокирована")
        
    def update_lock(self):
        """Поддержание блокировки"""
        if self.locked:
            # Постоянно возвращаем фокус на наше окно
            self.root.lift()
            self.root.focus_force()
            self.root.after(100, self.update_lock)
    
    def create_ui(self):
        """Создание пользовательского интерфейса (имитация требований)"""
        # Основная рамка
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=40, pady=40)
        main_frame.pack(expand=True)
        
        # Заголовок
        title = tk.Label(
            main_frame,
            text="⚠️ ВНИМАНИЕ! СИСТЕМА ЗАБЛОКИРОВАНА ⚠️",
            font=("Arial", 28, "bold"),
            fg="#FF0000",
            bg=self.bg_color,
            pady=20
        )
        title.pack()
        
        # Текст "требования" (демонстрационный)
        demand_text = """
        Якобы обнаружено нарушение безопасности!
        
        Для разблокировки выполните следующие действия:
        
        1. Не пытайтесь перезагрузить компьютер
        2. Не пытайтесь закрыть это окно
        3. Следуйте инструкциям на экране
        
        Это ДЕМОНСТРАЦИЯ для образовательного проекта!
        Код завершится автоматически через 30 секунд.
        """
        
        demand_label = tk.Label(
            main_frame,
            text=demand_text,
            font=("Arial", 14),
            fg=self.text_color,
            bg=self.bg_color,
            justify=tk.LEFT
        )
        demand_label.pack(pady=20)
        
        # Фейковое поле для ввода кода
        code_frame = tk.Frame(main_frame, bg=self.bg_color)
        code_frame.pack(pady=20)
        
        tk.Label(
            code_frame,
            text="Код разблокировки:",
            font=("Arial", 12),
            fg=self.text_color,
            bg=self.bg_color
        ).pack(side=tk.LEFT, padx=5)
        
        self.code_entry = tk.Entry(
            code_frame,
            font=("Arial", 14),
            width=20,
            show="*"
        )
        self.code_entry.pack(side=tk.LEFT, padx=5)
        
        # Кнопка "разблокировки"
        unlock_btn = tk.Button(
            main_frame,
            text="РАЗБЛОКИРОВАТЬ",
            font=("Arial", 12, "bold"),
            bg="#4CAF50",
            fg="white",
            padx=30,
            pady=10,
            command=self.safe_exit  # В ДЕМО-версии просто выходит
        )
        unlock_btn.pack(pady=20)
        
        # Предупреждение о демо-режиме
        demo_warning = tk.Label(
            main_frame,
            text="ДЕМОНСТРАЦИОННЫЙ РЕЖИМ | ОБРАЗОВАТЕЛЬНЫЙ ПРОЕКТ",
            font=("Arial", 10),
            fg="#FFD700",
            bg=self.bg_color,
            pady=10
        )
        demo_warning.pack()
        
    def safe_exit(self):
        """Безопасный выход из демонстрации"""
        self.locked = False
        # Восстановление стандартных настроек
        ctypes.windll.user32.SystemParametersInfoW(0x005B, 0, False, 0)
        self.root.destroy()
        print("[✓] Демонстрация завершена. Система разблокирована.")
        
    def run(self, duration=30):
        """Запуск демонстрации с авто-завершением через duration секунд"""
        self.create_ui()
        print(f"[!] Запуск демонстрации винлокера на {duration} секунд...")
        
        # Автоматическое завершение для безопасности
        self.root.after(duration * 1000, self.safe_exit)
        
        self.root.mainloop()


# Точка входа с множественными проверками безопасности
if __name__ == "__main__":
    print("="*60)
    print("ВНИМАНИЕ! Это образовательная демонстрация!")
    print("Запускайте только в изолированной среде (виртуальная машина)")
    print("="*60)
    
    # Проверка на запуск в ВМ (упрощённая)
    response = input("Продолжить запуск демонстрации? (да/нет): ").strip().lower()
    
    if response == "да":
        print("[!] Запуск демонстрации...")
        print("[!] Для принудительного выхода: Alt+F4 (если доступно)")
        print("[!] Или дождитесь автоматического завершения")
        
        # Отключаем безопасные комбинации
        disable_safety_keys()
        
        # Запускаем демонстрацию
        locker = DemoWindowLocker()
        locker.run(duration=30)  # Авто-завершение через 30 секунд
        
    else:
        print("[✓] Запуск отменён пользователем")
        sys.exit(0)