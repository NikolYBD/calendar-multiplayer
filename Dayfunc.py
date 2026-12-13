import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date
from calendar import monthrange

# данные расписания хранятся в памяти до закрытия приложения потому шо а шо вы хотите то
my_schedules = {}
STATUS_COLORS = {
    "Свободен": "#b7e4c7",
    "Занят": "#f4b6b6",
    "Не беспокоить": "#ffe69a",
}


# панель действий при выборе дня календаря
def open_day_functions(root, selected_date):
    window = tk.Toplevel(root)
    window.title(f"Функции на {selected_date.strftime('%d.%m.%Y')}")
    window.geometry("440x600")
    window.transient(root)

    tk.Label(
        window, text=selected_date.strftime("%d.%m.%Y"),
        font=("Arial", 16, "bold"), bg="#263b59", fg="white", pady=10
    ).pack(fill="x")

    body = tk.Frame(window, padx=12, pady=10)
    body.pack(fill="both", expand=True)


    # cоздание события, НЕРАБОТАЕТ Т.К. НЕ МОИ ОБЯЗАНОСТИ НА ДАННЫЙ МОМЕНТ!!!!!
    event_box = tk.LabelFrame(body, text="Задать событие на день", padx=8, pady=8)
    event_box.pack(fill="x", pady=5)

    def add_time_entry(parent, placeholder):
        entry = tk.Entry(parent, fg="#888888")
        entry.insert(0, placeholder)

        def on_focus_in(_event):
            if entry.get() == placeholder:
                entry.delete(0, "end")
                entry.config(fg="#222222")

        def on_focus_out(_event):
            if not entry.get().strip():
                entry.delete(0, "end")
                entry.insert(0, placeholder)
                entry.config(fg="#888888")

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)
        return entry

    tk.Label(event_box, text="Время с:").pack(anchor="w")
    event_time_from = add_time_entry(event_box, "00:00")
    event_time_from.pack(fill="x", pady=(0, 4))
    
    tk.Label(event_box, text="Время до:").pack(anchor="w")
    event_time_to = add_time_entry(event_box, "00:00")
    event_time_to.pack(fill="x", pady=(0, 5))
    
    tk.Label(event_box, text="Описание:").pack(anchor="w")
    event_description = tk.Entry(event_box)
    event_description.pack(fill="x", pady=(0, 5))
    
    tk.Button(event_box, text="Задать (заглушка, неработает)", command=None).pack(anchor="e")

    # cвоё расписание: один диапазон времени и один статус на выбранный день/на каждый недели день месяца
    schedule_box = tk.LabelFrame(body, text="Задать своё расписание на день", padx=8, pady=8)
    schedule_box.pack(fill="x", pady=5)

    tk.Label(schedule_box, text="Время с:").pack(anchor="w")
    schedule_time_from = add_time_entry(schedule_box, "00:00")
    schedule_time_from.pack(fill="x", pady=(0, 4))
    tk.Label(schedule_box, text="Время до:").pack(anchor="w")
    schedule_time_to = add_time_entry(schedule_box, "00:00")
    schedule_time_to.pack(fill="x", pady=(0, 5))

    tk.Label(schedule_box, text="Занятость:").pack(anchor="w")
    status_var = tk.StringVar(value="Свободен")
    status_combo = ttk.Combobox(
        schedule_box, textvariable=status_var,
        values=list(STATUS_COLORS), state="readonly"
    )
    status_combo.pack(fill="x", pady=(0, 6))

    repeat_var = tk.BooleanVar(value=False)
    tk.Checkbutton(
        schedule_box,
        text="Задать то же расписание для всех таких же дней недели этого месяца",
        variable=repeat_var, wraplength=350, justify="left"
    ).pack(anchor="w", pady=6)

    def read_schedule_time(entry, placeholder):
        value = entry.get().strip()
        if value == placeholder:
            value = ""
        try:
            hour_text, minute_text = value.split(":")
            hour, minute = int(hour_text), int(minute_text)
            if not (0 <= hour <= 23 and 0 <= minute <= 59):
                raise ValueError
            return f"{hour:02d}:{minute:02d}"
        except (ValueError, TypeError):
            raise ValueError("Введите время в формате ЧЧ:ММ")

    def save_schedule():
        try:
            time_from = read_schedule_time(schedule_time_from, "00:00")
            time_to = read_schedule_time(schedule_time_to, "00:00")
            if time_to <= time_from:
                raise ValueError("Время окончания должно быть позже времени начала.")
        except ValueError as error:
            messagebox.showerror("Проверьте время", str(error), parent=window)
            return

        schedule = {"from": time_from, "to": time_to, "status": status_var.get()}
        my_schedules[selected_date] = schedule.copy()
        if repeat_var.get():
            total_days = monthrange(selected_date.year, selected_date.month)[1]
            for day_num in range(1, total_days + 1):
                day = date(selected_date.year, selected_date.month, day_num)
                if day.weekday() == selected_date.weekday():
                    my_schedules[day] = schedule.copy()
        window.destroy()

    tk.Button(
        schedule_box, text="Сохранить расписание", command=save_schedule,
        bg="#263b59", fg="white", padx=10, pady=5
    ).pack(anchor="e", pady=4)


# отдельное окно просмотра сохранённого расписания, то самое
def show_own_schedule(root):
    today = date.today()
    window = tk.Toplevel(root)
    window.title("Моё расписание")
    window.geometry("460x520")

    tk.Label(
        window, text="Моё расписание",
        font=("Arial", 16, "bold"), bg="#263b59", fg="white", pady=10
    ).pack(fill="x")

    # тут фичу склодил шоб листать можно было
    canvas = tk.Canvas(window, highlightthickness=0)
    scrollbar = ttk.Scrollbar(window, orient="vertical", command=canvas.yview)
    listing = tk.Frame(canvas)
    listing.bind("<Configure>", lambda _e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=listing, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    count = 0
    days_in_month = monthrange(today.year, today.month)[1]
    
    # выписываем по порядку всё расписание
    for day_num in range(1, days_in_month + 1):
        current = date(today.year, today.month, day_num)
        schedule = my_schedules.get(current)
        if schedule is None:
            continue
        count += 1
        group = tk.LabelFrame(listing, text=current.strftime("%d.%m.%Y"), padx=6, pady=5)
        group.pack(fill="x", padx=8, pady=4)
        status = schedule["status"]
        tk.Label(
            group, text=f'{schedule["from"]} — {schedule["to"]}: {status}',
            bg=STATUS_COLORS[status], anchor="w", padx=5
        ).pack(fill="x", pady=1)

    if count == 0:
        tk.Label(listing, text="На этот месяц расписание ещё не задано.").pack(padx=15, pady=20)



if __name__ == "__main__":
    root = tk.Tk()
    root.title("чек")
    

    root.mainloop()
