import tkinter as tk



window = tk.Tk()

window.title("Герой и питомец")

window.geometry("400x300")



tk.Label(window, text="Имя героя:").pack()

hero_entry = tk.Entry(window)

hero_entry.pack()



tk.Label(window, text="Имя питомца:").pack()

pet_entry = tk.Entry(window)

pet_entry.pack()



pet_type = tk.StringVar(value="Выберите питомца")

options = ["Кот", "Пёс", "Попугай", "Черепаха"]

pet_menu = tk.OptionMenu(window, pet_type, *options)

pet_menu.pack()



def Show_info():

    hero_name = hero_entry.get().strip()

    pet_name = pet_entry.get().strip()

    selected_type = pet_type.get()



    if hero_name and pet_name:

        result_label.config(text=f"Герой: {hero_name},\n Питомец: {pet_name}, {selected_type}",fg="blue")

    else:

        result_label.config(text="Ошибка: заполните все поля.", fg="red")



tk.Button(window, text="Показать информацию", command=Show_info).pack()



result_label = tk.Label(window, text="", fg="blue")

result_label.pack(pady=10)

# коммент

window.mainloop()