import tkinter as tk
from tkinter import messagebox, ttk

import catalog
import filters

BLUE = "#3b6ea5"
LIGHT = "#eef2f7"
FONT = ("Segoe UI", 11)


# кестені жаңарту
def update_table():
    table.delete(*table.get_children())

    result = catalog.search_by_title(search_entry.get().strip())
    if filter_box.get() != "Барлығы":
        result = filters.filter_materials(result, file_format=filter_box.get())

    for item in result:
        table.insert("", "end", values=(item["title"], item["subject"], item["format"]))
    count_label.config(text="Табылғаны: " + str(len(result)))


# "Қосу" батырмасы
def add_click():
    title = title_entry.get().strip()
    subject = subject_entry.get().strip()

    if title == "" or subject == "":
        messagebox.showwarning("Қате", "Атауы мен пәнін толтырыңыз!")
        return

    answer = catalog.add_material(title, subject, format_box.get())
    messagebox.showinfo("Каталог", answer)
    title_entry.delete(0, tk.END)
    subject_entry.delete(0, tk.END)
    update_table()


# "Тазалау" батырмасы
def clear_click():
    search_entry.delete(0, tk.END)
    filter_box.set("Барлығы")
    update_table()


root = tk.Tk()
root.title("Оқу материалдары")
root.geometry("900x480")
root.resizable(False, False)
root.config(bg=LIGHT)

# тақырып
header = tk.Label(root, text="Оқу материалдары каталогы", bg=BLUE, fg="white",
                  font=("Segoe UI", 16, "bold"), pady=12)
header.pack(fill="x")

# сол жақ: жаңа материал қосу
left = tk.Frame(root, bg="white", padx=15, pady=15)
left.pack(side="left", fill="y", padx=15, pady=15)

tk.Label(left, text="Жаңа материал", bg="white", font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 10))

tk.Label(left, text="Атауы:", bg="white", font=FONT).pack(anchor="w")
title_entry = tk.Entry(left, font=FONT, width=22, relief="solid", bd=1)
title_entry.pack(pady=(2, 10), ipady=3)

tk.Label(left, text="Пәні:", bg="white", font=FONT).pack(anchor="w")
subject_entry = tk.Entry(left, font=FONT, width=22, relief="solid", bd=1)
subject_entry.pack(pady=(2, 10), ipady=3)

tk.Label(left, text="Форматы:", bg="white", font=FONT).pack(anchor="w")
format_box = ttk.Combobox(left, values=["PDF", "Видео", "Презентация"], font=FONT, width=20, state="readonly")
format_box.set("PDF")
format_box.pack(pady=(2, 18), ipady=2)

tk.Button(left, text="Қосу", bg=BLUE, fg="white", font=("Segoe UI", 11, "bold"),
          relief="flat", command=add_click).pack(fill="x", ipady=3)

# оң жақ: іздеу, сүзгі және кесте
right = tk.Frame(root, bg=LIGHT)
right.pack(side="left", fill="both", expand=True, padx=(0, 15), pady=15)

top = tk.Frame(right, bg=LIGHT)
top.pack(fill="x", pady=(0, 10))

tk.Label(top, text="Іздеу:", bg=LIGHT, font=FONT).pack(side="left")
search_entry = tk.Entry(top, font=FONT, width=16, relief="solid", bd=1)
search_entry.pack(side="left", padx=(5, 12), ipady=3)
search_entry.bind("<KeyRelease>", lambda event: update_table())

tk.Label(top, text="Форматы:", bg=LIGHT, font=FONT).pack(side="left")
filter_box = ttk.Combobox(top, values=["Барлығы", "PDF", "Видео", "Презентация"], font=FONT, width=12, state="readonly")
filter_box.set("Барлығы")
filter_box.pack(side="left", padx=(5, 12), ipady=2)
filter_box.bind("<<ComboboxSelected>>", lambda event: update_table())

tk.Button(top, text="Тазалау", font=FONT, relief="groove", command=clear_click).pack(side="left")

style = ttk.Style()
style.configure("Treeview", font=FONT, rowheight=28)
style.configure("Treeview.Heading", font=("Segoe UI", 11, "bold"))

table = ttk.Treeview(right, columns=("title", "subject", "format"), show="headings")
table.heading("title", text="Атауы")
table.heading("subject", text="Пәні")
table.heading("format", text="Форматы")
table.column("title", width=230)
table.column("subject", width=200)
table.column("format", width=120)
table.pack(fill="both", expand=True)

count_label = tk.Label(right, bg=LIGHT, font=FONT)
count_label.pack(anchor="w", pady=(8, 0))

# мысал материалдар
catalog.add_material("Git негіздері", "Нұсқаны басқару", "PDF")
catalog.add_material("Git тармақтары", "Нұсқаны басқару", "Видео")
catalog.add_material("Python циклдері", "Бағдарламалау", "PDF")
catalog.add_material("HTML кестелері", "Веб-әзірлеу", "Презентация")
update_table()

root.mainloop()