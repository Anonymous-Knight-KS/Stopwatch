import tkinter as tk
from tkinter import messagebox
import threading
import time
from playsound import playsound

def countdown(seconds):
    while seconds > 0:
        mins = seconds // 60
        secs = seconds % 60

        timer_label.config(text=f"{mins:02d}:{secs:02d}")

        time.sleep(1)
        seconds -= 1

    timer_label.config(text="00:00")
    messagebox.showinfo("Timer", "Time is up!")
    playsound("mixkit-sound.wav")

def start_timer():
    try:
        seconds = int(time_entry.get())
        threading.Thread(target=countdown, args=(seconds,), daemon=True).start()
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Main Window
root = tk.Tk()
root.title("Countdown Timer")
root.geometry("350x250")
root.resizable(False, False)

# Heading
heading = tk.Label(root, text="Countdown Timer", font=("Arial", 18, "bold"))
heading.pack(pady=10)

# Input
time_entry = tk.Entry(root, font=("Arial", 14), justify="center")
time_entry.pack(pady=10)
time_entry.insert(0, "")

# Start Button
start_btn = tk.Button(
    root,
    text="Start Timer",
    font=("Arial", 12),
    command=start_timer
)
start_btn.pack(pady=10)

# Timer Display
timer_label = tk.Label(
    root,
    text="00:00",
    font=("Arial", 32, "bold")
)
timer_label.pack(pady=20)

root.mainloop()