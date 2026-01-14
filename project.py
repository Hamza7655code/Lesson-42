import tkinter as tk

def calculate_interest():
    principal_amount = int(principal_entry.get())
    time_period = int(time_entry.get())
    interest_rate = int(rate_entry.get())

    simple_interest = principal_amount * time_period * interest_rate / 100
    compound_interest = principal_amount * ((1 + interest_rate / 100) ** time_period) - principal_amount

    output_label["text"] = "SI: " + str(simple_interest) + "\nCI: " + str(compound_interest)

root = tk.Tk()
root.title("Interest App")

tk.Label(root, text="Principal").pack()
principal_entry = tk.Entry(root)
principal_entry.pack()

tk.Label(root, text="Time").pack()
time_entry = tk.Entry(root)
time_entry.pack()

tk.Label(root, text="Rate").pack()
rate_entry = tk.Entry(root)
rate_entry.pack()

tk.Button(root, text="Calculate", command=calculate_interest).pack()

output_label = tk.Label(root, text="")
output_label.pack()

root.mainloop()
