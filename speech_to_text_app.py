import speech_recognition as sr
import tkinter as tk
from tkinter import messagebox
def start_listening():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        label.config(text="🎙️ Listening... Speak now!")
        window.update()
        try:
            audio = r.listen(source, timeout=5)
            label.config(text="🔍 Recognizing speech...")
            text = r.recognize_google(audio)
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END, text)
            label.config(text="✅ Done! You can speak again.")
        except sr.WaitTimeoutError:
            label.config(text="⏰ You didn’t say anything!")
        except sr.UnknownValueError:
            label.config(text="❌ Sorry, I couldn’t understand.")
        except Exception as e:
            messagebox.showerror("Error", str(e))
window = tk.Tk()
window.title("🎤 Speech to Text App")
window.geometry("400x300")
window.config(bg="#202124")
label = tk.Label(window, text="Press 'Start Speaking' and talk", fg="white", bg="#202124", font=("Arial", 12))
label.pack(pady=10)
button = tk.Button(window, text="🎙️ Start Speaking", command=start_listening, bg="#4285F4", fg="white", font=("Arial", 12), relief="raised")
button.pack(pady=10)
text_box = tk.Text(window, height=8, width=40, wrap='word', font=("Arial", 11))
text_box.pack(pady=10)
window.mainloop()
