import tkinter as tk
from Calendar import setup_calendar


# Функция при нажатии на день
#Тут передаю эстафету Коле, пусть напишет добавление событий на дни
def on_day_click(selected_date):
    print("selected date:", selected_date)
    pass



# Создание главного окна
root = tk.Tk()
root.title("Календарь")
root.geometry("500x500")
root.minsize(300, 300)
root.configure(bg="#e8edf4")


# Настройка календаря
setup_calendar(root, on_day_click)


root.mainloop()