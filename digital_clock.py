# digital_clock.py
import tkinter as tk
from time import strftime

def update_time():
    now = strftime('%I:%M:%S %p')    # 12-hour format with AM/PM
    date = strftime('%A, %d %b %Y')  # e.g. Monday, 21 Sep 2025
    time_label.config(text=now)
    date_label.config(text=date)
    # call this function again after 200 milliseconds
    root.after(200, update_time)

root = tk.Tk()
root.title("Digital Clock")
root.resizable(False, False)
# Optional: set a fixed window size
root.geometry("420x160")

# Styling
time_label = tk.Label(root, font=('Helvetica', 48, 'bold'), padx=10, pady=10)
time_label.pack(fill='both', expand=True)

date_label = tk.Label(root, font=('Helvetica', 14), pady=5)
date_label.pack()

# Start clock
update_time()

# Close window when Esc pressed
root.bind('<Escape>', lambda e: root.destroy())

root.mainloop()
