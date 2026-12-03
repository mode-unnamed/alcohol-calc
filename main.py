import tkinter as tk
from tkinter import messagebox, simpledialog

def calculate():
    try:
        glass_ml = float(entry_glass.get())
        if glass_ml <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Введи положительное число мл стакана")
        return

    drinks = {
        "Водка": 40, "Виски": 40, "Коньяк": 40, "Ром": 40,
        "Джин": 40, "Самогон": 50, "Вино": 12, "Пиво": 5
    }
    drink_name = drink_var.get()
    strength = drinks.get(drink_name, 40)

    if strength >= 40:
        ratio = 2.0
    elif strength >= 20:
        ratio = 1.5
    elif strength >= 10:
        ratio = 1.0
    else:
        ratio = 0.5

    alcohol_ml = glass_ml / (1 + ratio)
    zapivon_ml = glass_ml - alcohol_ml

    tips = {
        "Водка": "рассол, томатный/яблочный сок, морс",
        "Самогон": "рассол, морс, солёные огурчики",
        "Виски": "кола, имбирный эль, содовая с лаймом",
        "Ром": "кола, имбирный эль",
        "Коньяк": "чай, кофе, виноградный сок",
        "Джин": "тоник, грейпфрутовый сок",
        "Вино": "вода, сыр, фрукты",
        "Пиво": "вода",
    }
    tip = tips.get(drink_name, "вода или сок по вкусу")

    result = (
        f"Напиток: {drink_name} ({strength}%)\n"
        f"Стакан: {glass_ml:.0f} мл\n\n"
        f"🥃 Алкоголь: {alcohol_ml:.0f} мл\n"
        f"🥤 Запивон: {zapivon_ml:.0f} мл\n\n"
        f"Пропорция 1 : {ratio}\n\n"
        f"💡 Лучший запивон: {tip}"
    )
    messagebox.showinfo("Результат", result)

root = tk.Tk()
root.title("Калькулятор запивона")
root.geometry("340x220")
root.resizable(False, False)

tk.Label(root, text="Объём стакана, мл:").pack(pady=(15, 0))
entry_glass = tk.Entry(root, justify="center")
entry_glass.insert(0, "200")
entry_glass.pack(pady=5)

tk.Label(root, text="Что пьёшь:").pack(pady=(10, 0))
drink_var = tk.StringVar(value="Водка")
tk.OptionMenu(root, drink_var, "Водка", "Виски", "Коньяк", "Ром",
              "Джин", "Самогон", "Вино", "Пиво").pack(pady=5)

tk.Button(root, text="Рассчитать", command=calculate,
          bg="#4CAF50", fg="white", width=20).pack(pady=15)

root.mainloop()