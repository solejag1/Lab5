import tkinter as tk
from tkinter import filedialog, messagebox
import os

def select_file():
    file_path = filedialog.askopenfilename(
        title="Выберите файл",
        filetypes=[
            ("Все файлы", "*.*"),
            ("Текстовые файлы", "*.txt"),
            ("Документы Word", "*.docx;*.doc"),
            ("PDF файлы", "*.pdf"),
            ("Изображения", "*.png;*.jpg;*.jpeg;*.gif"),
            ("Python файлы", "*.py")
        ]
    )

    if file_path:
        path_label.config(text=f"Путь: {file_path}")
        file_name = os.path.basename(file_path)
        file_size = os.path.getsize(file_path)

        if file_size < 1024:
            size_str = f"{file_size} байт"
        elif file_size < 1024 * 1024:
            size_str = f"{file_size / 1024:.2f} КБ"
        else:
            size_str = f"{file_size / (1024 * 1024):.2f} МБ"

        info_label.config(
            text=f"Имя файла: {file_name}\n"
                 f"Размер: {size_str}\n"
                 f"Расширение: {os.path.splitext(file_name)[1]}"
        )

        open_button.config(state=tk.NORMAL)
        current_file.set(file_path)

def open_selected_file():
    file_path = current_file.get()
    if file_path:
        try:
            os.startfile(file_path)
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось открыть файл:\n{str(e)}")

def clear_selection():
    path_label.config(text="Файл не выбран")
    info_label.config(text="")
    open_button.config(state=tk.DISABLED)
    current_file.set("")

root = tk.Tk()
root.title("Диалог выбора файла (Windows)")
root.geometry("600x400")
root.resizable(False, False)

current_file = tk.StringVar()

title_label = tk.Label(
    root,
    text="Выбор файла - Windows версия",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=15)

display_frame = tk.LabelFrame(root, text="Выбранный файл", font=("Arial", 11), padx=10, pady=10)
display_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

path_label = tk.Label(
    display_frame,
    text="Файл не выбран",
    font=("Arial", 10),
    fg="gray",
    wraplength=550,
    justify=tk.LEFT
)
path_label.pack(pady=5, anchor=tk.W)

info_label = tk.Label(
    display_frame,
    text="",
    font=("Arial", 10),
    justify=tk.LEFT
)
info_label.pack(pady=10, anchor=tk.W)

button_frame = tk.Frame(root)
button_frame.pack(pady=20)

select_button = tk.Button(
    button_frame,
    text="📁 Выбрать файл",
    command=select_file,
    font=("Arial", 12, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=20,
    pady=10,
    cursor="hand2"
)
select_button.pack(side=tk.LEFT, padx=10)

open_button = tk.Button(
    button_frame,
    text="📄 Открыть файл",
    command=open_selected_file,
    font=("Arial", 12),
    bg="#2196F3",
    fg="white",
    padx=20,
    pady=10,
    state=tk.DISABLED,
    cursor="hand2"
)
open_button.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(
    button_frame,
    text="🗑️ Очистить",
    command=clear_selection,
    font=("Arial", 12),
    bg="#f44336",
    fg="white",
    padx=20,
    pady=10,
    cursor="hand2"
)
clear_button.pack(side=tk.LEFT, padx=10)

instruction = tk.Label(
    root,
    text="Нажмите 'Выбрать файл' для открытия диалогового окна",
    font=("Arial", 9),
    fg="gray"
)
instruction.pack(pady=10)

root.mainloop()