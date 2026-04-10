import tkinter as tk
from tkinter import messagebox

def submit():
    name = name_entry.get()
    age = age_entry.get()
    mood = mood_entry.get()

    result = f"Hello {name} 🙋‍♂️!\n"

    try:
        if int(age) >= 18:
            result += "You are a young man 🧔\n"
        else:
            result += "You are a child 👦\n"
    except:
        messagebox.showerror("Error", "Please enter a valid age")
        return

    if mood.lower() == "happy":
        result += "Great! Why are you happy? 😀"
    elif mood.lower() == "sad":
        result += "Sorry to hear that 😥 Why are you sad?"
    else:
        result += "Mood not recognized 😐"

    output_label.config(text=result)


# window
window = tk.Tk()
window.title("Simple App")
window.geometry("350x300")

# inputs
tk.Label(window, text="What is your name?").pack()
name_entry = tk.Entry(window)
name_entry.pack()

tk.Label(window, text="What is your age?").pack()
age_entry = tk.Entry(window)
age_entry.pack()

tk.Label(window, text="How are you? (happy/sad)").pack()
mood_entry = tk.Entry(window)
mood_entry.pack()

tk.Button(window, text="Submit", command=submit).pack(pady=10)

output_label = tk.Label(window, text="", wraplength=300, justify="left")
output_label.pack()

window.mainloop()