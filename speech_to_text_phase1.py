# speech_to_text_phase1.py
# Phase 1: record -> speech-to-text -> grammar correction -> save
# Works with sounddevice + SpeechRecognition (Google) + language_tool_python

import os
import time
import sounddevice as sd
import numpy as np
import wave
import speech_recognition as sr
import language_tool_python
import pyttsx3

# ----- Config -----
FS = 44100          # sample rate
CHANNELS = 1        # mono
DURATION = 5        # seconds (change if you want longer recording)
OUT_WAV = "latest_recording.wav"
OUTPUT_TXT = "transcribed_corrected.txt"

# ----- Helpers -----
def record_wav(filename=OUT_WAV, duration=DURATION, fs=FS, channels=CHANNELS):
    print("🎤 Recording for {} seconds... Speak now!".format(duration))
    audio = sd.rec(int(duration * fs), samplerate=fs, channels=channels, dtype='int16')
    sd.wait()
    # Save as WAV (16-bit PCM)
    with wave.open(filename, 'wb') as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(2)  # 2 bytes for 'int16'
        wf.setframerate(fs)
        wf.writeframes(audio.tobytes())
    print("✅ Recording saved to", filename)
    return filename

def recognize_with_speech_recognition(wav_file):
    r = sr.Recognizer()
    with sr.AudioFile(wav_file) as source:
        audio_data = r.record(source)
    try:
        print("🔎 Recognizing (Google Web Speech API)...")
        text = r.recognize_google(audio_data)
        print("🗣️ Recognized:", text)
        return text
    except sr.UnknownValueError:
        print("⚠️ Google Speech could not understand audio")
        return ""
    except sr.RequestError as e:
        print("⚠️ Could not request results from Google Speech service; check internet. Error:", e)
        return ""

def correct_text_with_language_tool(text):
    if not text:
        return ""
    tool = language_tool_python.LanguageTool('en-US')
    matches = tool.check(text)
    corrected = language_tool_python.utils.correct(text, matches)
    return corrected

def speak_text(text):
    if not text:
        return
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def save_text_file(text, filename=OUTPUT_TXT):
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(text)
    print("💾 Saved corrected text to", filename)

# ----- Main Flow -----
def main():
    print("=== Phase 1: Speech → Text → Grammar correction ===")
    # 1) Record
    wavfile = record_wav(duration=DURATION)

    # 2) Speech-to-text
    raw_text = recognize_with_speech_recognition(wavfile)

    # 3) Grammar correction
    corrected = correct_text_with_language_tool(raw_text)
    if corrected:
        print("\n✅ Corrected Text:\n", corrected)
    else:
        print("\n❌ No corrected text available.")

    # 4) Save and (optional) speak back
    if corrected:
        save_text_file(corrected)
        # Uncomment next line to enable voice feedback
        # speak_text(corrected)

if __name__ == "__main__":
    main()