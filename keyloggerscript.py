import tkinter as tk
from datetime import datetime

def on_press(event):
    key = event.keysym

    with open("keystrokes.txt", "a") as f:
        timestamp = datetime.now().strftime("%H:%M:%S")
        f.write(f"[{timestamp}] {key} pressed\n")

root = tk.Tk()
root.title("Keyboard Monitoring Lab")
root.geometry("400x250")

label = tk.Label(
    root,
    text="Type inside this window to test keyboard events",
    wraplength=350
)
label.pack(pady=30)

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

entry.bind("<KeyPress>", on_press)

root.mainloop()