import tkinter as tk
from tkinter import messagebox
import random
import json
import os

# Предопределённые задачи
tasks = [
    {"text": "Прочитать статью", "type": "учёба"},
    {"text": "Сделать зарядку", "type": "спорт"},
    {"text": "Ответить на письмо", "type": "работа"},
    {"text": "Погулять на улице", "type": "спорт"},
    {"text": "Пара задач по математике", "type": "учёба"},
    {"text": "Обновить отчёт", "type": "работа"}
]

history_file = "history.json"

class RandomTaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Task Generator")

        # Загружаем историю
        self.history = self.load_history()

        # Текущий фильтр
        self.filters = {"учёба": tk.BooleanVar(value=True),
                        "спорт": tk.BooleanVar(value=True),
                        "работа": tk.BooleanVar(value=True)}

        # Создаем интерфейс
        self.create_widgets()

    def create_widgets(self):
        # Фильтры
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(pady=5)

        for t in self.filters:
            cb = tk.Checkbutton(filter_frame, text=t, variable=self.filters[t], command=self.update_task_list)
            cb.pack(side=tk.LEFT)

        # Кнопка для генерации задачи
        self.btn_generate = tk.Button(self.root, text="Сгенерировать задачу", command=self.generate_task)
        self.btn_generate.pack(pady=10)

        # Поле для отображения сгенерированной задачи
        self.task_label = tk.Label(self.root, text="", font=("Arial", 14))
        self.task_label.pack(pady=5)

        # История задач
        self.history_listbox = tk.Listbox(self.root, width=50)
        self.history_listbox.pack(pady=5)
        self.update_history_display()

        # Поле для добавления новой задачи
        add_frame = tk.Frame(self.root)
        add_frame.pack(pady=5)

        self.new_task_entry = tk.Entry(add_frame, width=30)
        self.new_task_entry.pack(side=tk.LEFT)

        self.task_type_var = tk.StringVar(value="учёба")
        type_menu = tk.OptionMenu(add_frame, self.task_type_var, "учёба", "спорт", "работа")
        type_menu.pack(side=tk.LEFT, padx=5)

        self.btn_add = tk.Button(add_frame, text="Добавить задачу", command=self.add_task)
        self.btn_add.pack(side=tk.LEFT)

    def load_history(self):
        if os.path.exists(history_file):
            with open(history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_history(self):
        with open(history_file, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)

    def update_history_display(self):
        self.history_listbox.delete(0, tk.END)
        for item in self.history:
            self.history_listbox.insert(tk.END, f"{item['text']} [{item['type']}]")

    def get_filtered_tasks(self):
        selected_types = [t for t in self.filters if self.filters[t].get()]
        filtered = [task for task in tasks if task["type"] in selected_types]
        return filtered

    def generate_task(self):
        filtered_tasks = self.get_filtered_tasks()
        if not filtered_tasks:
            messagebox.showinfo("Информация", "Нет задач для текущего фильтра.")
            return
        task = random.choice(filtered_tasks)
        self.task_label.config(text=task["text"])
        # Добавляем в историю
        self.history.append(task)
        self.save_history()
        self.update_history_display()

    def add_task(self):
        text = self.new_task_entry.get().strip()
        t_type = self.task_type_var.get()
        if not text:
            messagebox.showwarning("Предупреждение", "Введите описание задачи.")
            return
        new_task = {"text": text, "type": t_type}
        tasks.append(new_task)
        # Также добавляем в историю и сохраняем
        self.history.append(new_task)
        self.save_history()
        self.update_history_display()
        self.new_task_entry.delete(0, tk.END)

    def update_task_list(self):
        # Обновляем виджет при изменении фильтров (если нужно)
        pass

if __name__ == "__main__":
    root = tk.Tk()
    app = RandomTaskApp(root)
    root.mainloop()