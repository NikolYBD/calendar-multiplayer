import tkinter as tk
from datetime import date
from calendar import monthrange


months = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]

today = date.today()
c_month = today.month - 1
c_year = today.year

month_label = None
days_frame = None
on_day_click = None


# Создание элементов календаря
def setup_calendar(root, click_function, own_schedule_function=None):  # own_schedule_function - связь кнопки между файлами
    global month_label, days_frame, on_day_click

    on_day_click = click_function

    month_label = tk.Label(
        root,
        text=f"{months[c_month]} {c_year}",
        font=("Arial", 24, "bold"),
        relief="solid",
        bd=1,
        padx=8,
        pady=10,
        bg="#263b59",
        fg="white"
    )
    month_label.grid(row=0, column=0, columnspan=10)

    days_frame = tk.Frame(root, bg="#cbd5e1")
    days_frame.grid(row=2, column=0, columnspan=5, sticky="nsew")

    # Кнопки переключения месяцев
    prev_button = tk.Button(
        root,
        text="<",
        command=lambda: change_month(-1),
        font=("Arial", 18),
        width=3,
        height=2,
        bg="#d5dfed",
        fg="#263b59",
        activebackground="#b9cbea",
        relief="flat",
        bd=0
    )

    next_button = tk.Button(
        root,
        text=">",
        command=lambda: change_month(1),
        font=("Arial", 18),
        width=3,
        height=2,
        bg="#d5dfed",
        fg="#263b59",
        activebackground="#b9cbea",
        relief="flat",
        bd=0
    )

    prev_button.grid(row=0, column=0, padx=(12, 5), pady=10, sticky="nw")
    next_button.grid(row=0, column=3, padx=(12, 5), pady=10, sticky="ne")

    root.grid_columnconfigure(1, weight=1)
    root.grid_rowconfigure(2, weight=1)

    for column in range(7):
        days_frame.grid_columnconfigure(column, weight=1, uniform="days")

    for row in range(7):
        days_frame.grid_rowconfigure(row, weight=1, uniform="days")

    # доп от Николая: кнопка просмотра своего расписания
    if own_schedule_function is not None:
        tk.Button(
            root,
            text="Моё расписание",
            command=own_schedule_function,
            font=("Arial", 11, "bold"),
            bg="#d5dfed",
            fg="#263b59",
            relief="flat"
        ).grid(row=3, column=0, columnspan=5, sticky="w", padx=10, pady=8)

    draw_calendar()


# Переключение месяцев
def change_month(step):
    global c_month, c_year
    c_year, c_month = divmod(c_year * 12 + c_month + step, 12)
    draw_calendar()


# Обработка нажатия на день
def select_day(day):
    selected_date = date(c_year, c_month + 1, day)
    on_day_click(selected_date)


# Отрисовка календаря
def draw_calendar():
    month_label.config(text=f"{months[c_month]} {c_year}")

    for widget in days_frame.winfo_children():
        widget.destroy()

    weekdays = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

    for column, name in enumerate(weekdays):
        w_days = tk.Label(
            days_frame,
            text=name,
            font=("Arial", 12, "bold"),
            relief="solid",
            bd=1,
            padx=8,
            pady=10,
            bg="#d5dfed",
            fg="#263b59"
        )
        w_days.grid(row=0, column=column, sticky="nsew", padx=1, pady=1)

    first_weekday, days_in_month = monthrange(c_year, c_month + 1)
    # Дни предыдущего месяца
    prev_year, prev_month = divmod(c_year * 12 + c_month - 1, 12)
    prev_days = monthrange(prev_year, prev_month + 1)[1]

    for column in range(first_weekday):
        previous_day = prev_days - first_weekday + column + 1
        tk.Label(
            days_frame,
            text=previous_day,
            font=("Arial", 12, "bold"),
            relief="solid",
            bd=1,
            padx=25,
            pady=10,
            fg="#b5b5b5",
            bg="#f5f5f5"
        ).grid(row=1, column=column, sticky="nsew", padx=1, pady=1)

    # Дни текущего месяца
    for day in range(1, days_in_month + 1):
        position = first_weekday + day - 1
        row = position // 7 + 1
        column = position % 7

        is_today = (
            c_year == today.year
            and c_month == today.month - 1
            and day == today.day
        )

        day_button = tk.Button(
            days_frame,
            text=day,
            font=("Arial", 12, "bold"),
            relief="solid",
            bd=1,
            padx=25,
            pady=10,
            bg="#bfdbfe" if is_today else (
                "#fcebdc" if column >= 5 else "#ffffff"
            ),
            fg="#1d4ed8" if is_today else "#334155",
            activebackground="#b9cbea",
            command=lambda d=day: select_day(d)
        )
        day_button.grid(row=row, column=column, sticky="nsew", padx=1, pady=1)
