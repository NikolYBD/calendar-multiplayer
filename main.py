import tkinter as tk
from Calendar import setup_calendar
from Dayfunc import open_day_functions, show_own_schedule




# Создание главного окна
root = tk.Tk()
root.title("Календарь")
root.geometry("500x500")
root.minsize(300, 300)
root.configure(bg="#e8edf4")

# Функция при нажатии на день
def on_day_click(selected_date):
    open_day_functions(root, selected_date)

# Настройка календаря
setup_calendar(root, on_day_click, own_schedule_function=lambda: show_own_schedule(root)) # доп: передаём обработчик кнопки "Моё расписание".


root.mainloop()
