import tkinter as tk
from gtts import gTTS
import os

def speak():
    text = text_box.get("1.0", tk.END).strip()

    if not text:
        return

    tts = gTTS(text=text, lang="en")
    tts.save("speech.mp3")

    os.startfile("speech.mp3")


root = tk.Tk()
root.title("Text to Speech")
root.geometry("500x350")
root.configure(bg="#1e1e1e")

text_box = tk.Text(
    root,
    height=10,
    width=50,
    font=("Segoe UI", 12),
    bg="#2b2b2b",
    fg="white",
    insertbackground="white",
    selectbackground="#4a90e2",
    relief="flat",
    padx=10,
    pady=10
)
text_box.pack(pady=20)

play_button = tk.Button(
    root,
    text="▶ Play",
    width=12,
    height=2,
    command=speak,
    font=("Segoe UI", 12, "bold"),
    bg="#4a90e2",
    fg="white",
    activebackground="#357abd",
    activeforeground="white",
    relief="flat",
    cursor="hand2"
)
play_button.pack()

root.mainloop()

