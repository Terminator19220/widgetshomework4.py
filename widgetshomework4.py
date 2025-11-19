import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(entry_principal.get())
        time = float(entry_time.get())
        rate = float(entry_rate.get())

        # Simple Interest
        simple_interest = (principal * time * rate) / 100

        # Compound Interest
        compound_interest = principal * ((1 + rate / 100) ** time) - principal

        result_text = (
            f"Simple Interest: {simple_interest:.2f}\n"
            f"Compound Interest: {compound_interest:.2f}"
        )
        messagebox.showinfo("Interest Calculation", result_text)
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")

# GUI Setup
root = tk.Tk()
root.title("Interest Calculator App")

# Labels and Entry Fields
tk.Label(root, text="Principal Amount:").grid(row=0, column=0, padx=10, pady=5, sticky="e")
entry_principal = tk.Entry(root)
entry_principal.grid(row=0, column=1, padx=10, pady=5)

tk.Label(root, text="Time Period (years):").grid(row=1, column=0, padx=10, pady=5, sticky="e")
entry_time = tk.Entry(root)
entry_time.grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Rate of Interest (%):").grid(row=2, column=0, padx=10, pady=5, sticky="e")
entry_rate = tk.Entry(root)
entry_rate.grid(row=2, column=1, padx=10, pady=5)

# Calculate Button
tk.Button(root, text="Calculate Interest", command=calculate_interest).grid(row=3, columnspan=2, pady=15)

root.mainloop()
