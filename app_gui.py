import tkinter as tk
from tkinter import messagebox, PhotoImage
import speech_recognition as sr
import language_tool_python


window = tk.Tk()
window.title(" Speech To Text App 💬")
window.geometry("750x750")
window.configure(bg="#E6F0FA")


try:
    logo = PhotoImage(file="logo.png")
    logo_label = tk.Label(window, image=logo, bg="#E6F0FA")
    logo_label.pack(pady=10)
except Exception as e:
    messagebox.showwarning("Logo Missing ⚠️", f"Could not load logo: {e}")


title_label = tk.Label(
    window,
    text="🎤  Speech To Text App",
    font=("Arial Rounded MT Bold", 20),
    bg="#E6F0FA",
    fg="#003366"
)
title_label.pack(pady=5)

text_box = tk.Text(
    window,
    wrap="word",
    font=("Arial", 13),
    height=15,
    width=80,
    bg="white",
    fg="black",
    relief="solid",
    borderwidth=2
)
text_box.pack(padx=15, pady=10, fill="both", expand=True)

recognizer = sr.Recognizer()


def record_speech():
    try:
        with sr.Microphone() as source:
            messagebox.showinfo("Speak Now 🎙️", "Start speaking... I’m listening!")
            audio = recognizer.listen(source)
            messagebox.showinfo("Processing", "Converting your speech to text...")
            text = recognizer.recognize_google(audio)
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, text)
    except Exception as e:
        messagebox.showerror("Error", f"Something went wrong: {e}")

def correct_grammar():
    text = text_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Empty!", "Please record or type something first.")
        return
    tool = language_tool_python.LanguageTool('en-US')
    corrected_text = tool.correct(text)
    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, corrected_text)
    messagebox.showinfo("Done ✅", "Grammar corrected successfully!")

def save_text():
    text = text_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Empty!", "Nothing to save!")
        return
    with open("transcribed_corrected.txt", "w", encoding="utf-8") as f:
        f.write(text)
    messagebox.showinfo("Saved 💾", "File saved as transcribed_corrected.txt")


button_frame = tk.Frame(window, bg="#E6F0FA")
button_frame.pack(pady=15)

record_btn = tk.Button(
    button_frame,
    text="🎙️ Record Speech",
    command=record_speech,
    bg="#90EE90",
    fg="black",
    width=20,
    height=2,
    font=("Arial", 10, "bold")
)
record_btn.grid(row=0, column=0, padx=10)

grammar_btn = tk.Button(
    button_frame,
    text="✅ Correct Grammar",
    command=correct_grammar,
    bg="#FFD700",
    fg="black",
    width=20,
    height=2,
    font=("Arial", 10, "bold")
)
grammar_btn.grid(row=0, column=1, padx=10)

save_btn = tk.Button(
    button_frame,
    text="💾 Save Text",
    command=save_text,
    bg="#87CEFA",
    fg="black",
    width=20,
    height=2,
    font=("Arial", 10, "bold")
)
save_btn.grid(row=0, column=2, padx=10)


window.mainloop()
