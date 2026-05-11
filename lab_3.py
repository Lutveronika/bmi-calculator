import tkinter as tk
from tkinter import messagebox


#  (логика расчёта)
def calculate_bmi(weight_kg, height_cm):
    """Рассчитывает ИМТ и возвращает категорию."""
    if weight_kg <= 0 or height_cm <= 0:
        raise ValueError("Вес и рост должны быть положительными числами")

    height_m = height_cm / 100.0
    bmi = weight_kg / (height_m * height_m)

    # Определение категории
    if bmi < 18.5:
        category = "Недостаточный вес"
    elif 18.5 <= bmi < 25:
        category = "Нормальный вес"
    else:
        category = "Ожирение"

    return round(bmi, 2), category

class BMIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🌸 Калькулятор ИМТ 🌸")
        self.root.geometry("400" + "x" + "480")
        self.root.resizable(False, False)

        # Цвета
        self.bg_color = "#FFF0F5"  # лавандово-розовый фон
        self.card_color = "#FFFFFF"  # белый
        self.primary_color = "#FFB6C1"  # нежно-розовый для рамок
        self.button_color = "#FFB6C1"  # розовая кнопка
        self.button_hover = "#FFC0CB"  # более светлый розовый при наведении
        self.text_color = "#4A4A4A"  # серый для текста (чёткий)
        self.result_normal = "#6B8E23"  # зелёный для нормы
        self.result_warning = "#CD5C5C"  # красный для проблем

        # Настройка главного окна
        self.root.configure(bg=self.bg_color)

        # Шрифты
        self.font_title = ("Segoe UI", 16, "bold")
        self.font_label = ("Segoe UI", 11)
        self.font_entry = ("Segoe UI", 12)
        self.font_button = ("Segoe UI", 12, "bold")
        self.font_bmi = ("Segoe UI", 28, "bold")
        self.font_category = ("Segoe UI", 14)

        self.create_widgets()

        # клавиша Enter
        self.root.bind('<Return>', lambda event: self.on_calculate())
        self.weight_entry.focus()

    def create_widgets(self):
        """Создание интерфейса"""
        title_label = tk.Label(
            self.root,
            text="🌸 Калькулятор ИМТ 🌸",
            font=self.font_title,
            fg=self.text_color,
            bg=self.bg_color
        )
        title_label.pack(pady=(25, 10))

        # Подзаголовок
        subtitle_label = tk.Label(
            self.root,
            text="Индекс массы тела",
            font=("Segoe UI", 10),
            fg=self.text_color,
            bg=self.bg_color
        )
        subtitle_label.pack(pady=(0, 20))

        # Белая карточка для ввода
        input_frame = tk.Frame(self.root, bg=self.card_color, relief="flat")
        input_frame.pack(pady=10, padx=30, fill="both")
        input_frame.configure(highlightbackground=self.primary_color, highlightthickness=2)

        # Поле Вес
        weight_label = tk.Label(
            input_frame,
            text="Вес (кг)",
            font=self.font_label,
            fg=self.text_color,
            bg=self.card_color
        )
        weight_label.pack(pady=(15, 5))

        self.weight_entry = tk.Entry(
            input_frame,
            font=self.font_entry,
            width=20,
            justify="center",
            bg="#FAFAFA",
            fg=self.text_color,
            relief="solid",
            bd=1
        )
        self.weight_entry.pack(pady=(0, 15))

        # Поле Рост
        height_label = tk.Label(
            input_frame,
            text="Рост (см)",
            font=self.font_label,
            fg=self.text_color,
            bg=self.card_color
        )
        height_label.pack(pady=(5, 5))

        self.height_entry = tk.Entry(
            input_frame,
            font=self.font_entry,
            width=20,
            justify="center",
            bg="#FAFAFA",
            fg=self.text_color,
            relief="solid",
            bd=1
        )
        self.height_entry.pack(pady=(0, 15))
        # Кнопка расчёта
        self.calc_button = tk.Button(
            input_frame,
            text="Рассчитать",
            command=self.on_calculate,
            font=self.font_button,
            bg=self.button_color,
            fg=self.text_color,
            relief="flat",
            cursor="hand2",
            width=20,
            height=1
        )
        self.calc_button.pack(pady=(5, 20))
        # Эффект наведения на кнопку
        self.calc_button.bind("<Enter>", self.on_button_hover)
        self.calc_button.bind("<Leave>", self.on_button_leave)
        # Белая карточка для результата
        result_frame = tk.Frame(self.root, bg=self.card_color, relief="flat")
        result_frame.pack(pady=20, padx=30, fill="both")
        result_frame.configure(highlightbackground=self.primary_color, highlightthickness=2)

        # Метка результата
        self.result_label = tk.Label(
            result_frame,
            text="",
            font=self.font_bmi,
            fg=self.text_color,
            bg=self.card_color
        )
        self.result_label.pack(pady=(20, 10))

        # Метка категории
        self.category_label = tk.Label(
            result_frame,
            text="",
            font=self.font_category,
            fg=self.text_color,
            bg=self.card_color
        )
        self.category_label.pack(pady=(0, 20))

        # Подсказка
        hint_label = tk.Label(
            self.root,
            text="🌸 Нажмите Enter для расчёта 🌸",
            font=("Segoe UI", 9),
            fg="#999999",
            bg=self.bg_color
        )
        hint_label.pack(pady=(5, 15))

    def on_button_hover(self, event):
        """Эффект при наведении на кнопку"""
        self.calc_button.configure(bg=self.button_hover)

    def on_button_leave(self, event):
        """Возврат цвета кнопки"""
        self.calc_button.configure(bg=self.button_color)

    def on_calculate(self):
        """Расчёт ИМТ"""
        try:
            # Получение данных
            weight = float(self.weight_entry.get())
            height = float(self.height_entry.get())

            # Валидация
            if weight <= 0 or height <= 0:
                raise ValueError("Вес и рост должны быть больше нуля")

            if weight > 300 or height > 250:
                raise ValueError("Пожалуйста, введите корректные значения")

            # Расчёт ИМТ
            bmi, category = calculate_bmi(weight, height)

            # Отображение результата
            self.result_label.config(text=str(bmi))
            self.category_label.config(text=category)

            # Изменение цвета в зависимости от категории
            if category == "Нормальный вес":
                self.result_label.config(fg=self.result_normal)
                self.category_label.config(fg=self.result_normal)
            else:
                self.result_label.config(fg=self.result_warning)
                self.category_label.config(fg=self.result_warning)

        except ValueError as e:
            messagebox.showerror("Ошибка", str(e))
            self.result_label.config(text="")
            self.category_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = BMIApp(root)
    root.mainloop()