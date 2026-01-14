from tkinter import *
from tkinter.filedialog import askopenfilename, asksaveasfilename

window = Tk()
window.title("Text editor")
window.geometry("600x500")
window.rowconfigure(0, minsize=800, weight=1)
window.columnconfigure(1, minsize=800, weight=1)

def open_file():
    filepath = askopenfilename(
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if not filepath:
        return

    t1.delete(1.0, END)
    with open(filepath, "r") as file:
        t1.insert(END, file.read())

    window.title(f"Text editor - {filepath}")

def save_file():
    filepath = asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
    )
    if not filepath:
        return

    with open(filepath, "w") as file:
        file.write(t1.get(1.0, END))

    window.title(f"Text editor - {filepath}")

t1 = Text(window)
f1 = Frame(window, relief=SUNKEN, bd=2)

bo = Button(f1, text="Openfile", command=open_file)
bs = Button(f1, text="Savefile", command=save_file)

bo.grid(row=0, column=0, padx=5, pady=5)
bs.grid(row=1, column=0, padx=5, pady=5)

f1.grid(row=0, column=0, sticky="ns")
t1.grid(row=0, column=1, sticky="nsew")

window.mainloop()
