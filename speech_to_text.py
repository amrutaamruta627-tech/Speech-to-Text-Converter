import sounddevice as sd
import numpy as np
import speech_recognition as sr
def record_audio(duration=10, fs=44100):
    print("🎤 Listening... Speak now!")
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait() 
    print("✅ Recording complete.")
    return np.squeeze(audio)
def recognize_speech():
    recognizer = sr.Recognizer()
    audio_data = record_audio()
    audio_data = sr.AudioData(audio_data.tobytes(), 44100, 2)
    try:
        print("🧠 Recognizing speech...")
        text = recognizer.recognize_google(audio_data)
        print(f"🗣️ You said: {text}")
    except sr.UnknownValueError:
        print("❌ Sorry, I couldn’t understand.")
    except sr.RequestError:
        print("⚠️ Couldn’t connect to the recognition service.")
recognize_speech()
