import tkinter as tk


def show_name():
    print(entry.get())


root = tk.Tk()
root.geometry("400x200")

entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(
    root,
    text="Submit",
    command=show_name
)

button.pack()

root.mainloop()