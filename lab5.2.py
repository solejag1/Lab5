import tkinter as tk


def show_text():
    input_text = text_entry.get()

    if input_text:
        result_label.config(text=f"Вы ввели: {input_text}")

        print(f"Текст из поля: {input_text}")

        text_entry.delete(0, tk.END)
    else:
        result_label.config(text="Пожалуйста, введите текст!")


root = tk.Tk()
root.title("Вывод текста")
root.geometry("400x250")  # Ширина x Высота
root.resizable(False, False)  # Запрещаем изменение размера окна


title_label = tk.Label(
    root,
    text="Введите текст и нажмите кнопку",
    font=("Arial", 14, "bold")
)
title_label.pack(pady=15)  # pady - отступ сверху и снизу


input_frame = tk.Frame(root)
input_frame.pack(pady=10)

input_label = tk.Label(
    input_frame,
    text="Текст:",
    font=("Arial", 12)
)
input_label.pack(side=tk.LEFT, padx=(0, 10))  # padx - отступ слева и справа

text_entry = tk.Entry(
    input_frame,
    width=30,
    font=("Arial", 12),
    bd=2,  # Толщина границы
    relief=tk.GROOVE  # Стиль границы
)
text_entry.pack(side=tk.LEFT)
text_entry.focus()  # Устанавливаем фокус на поле ввода при запуске

show_button = tk.Button(
    root,
    text="Вывести текст",
    command=show_text,  # Привязываем функцию к кнопке
    font=("Arial", 12, "bold"),
    bg="#4CAF50",  # Цвет фона (зеленый)
    fg="white",  # Цвет текста
    padx=20,  # Отступ по горизонтали
    pady=8,  # Отступ по вертикали
    activebackground="#45a049",  # Цвет фона при нажатии
    cursor="hand2"  # Изменяем курсор при наведении
)
show_button.pack(pady=15)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    fg="blue",  # Цвет текста
    wraplength=350  # Перенос текста если он слишком длинный
)
result_label.pack(pady=10)

hint_label = tk.Label(
    root,
    text="Подсказка: также можно нажать Enter в поле ввода",
    font=("Arial", 9),
    fg="gray"
)
hint_label.pack(pady=5)
root.bind('<Return>', lambda event: show_text())
root.mainloop()