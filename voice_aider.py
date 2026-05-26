#!/usr/bin/env python3
"""
Hands-free voice wrapper for Aider on Kali Linux.
Optimized for older hardware (2008 iMac).
Uses cloud STT + espeak-ng + pexpect for automation.
"""

import speech_recognition as sr
import subprocess
import time

WAKE_WORD = "hey aider"

recognizer = sr.Recognizer()

print("[Aider Voice] Calibrating microphone...")
with sr.Microphone() as source:
    recognizer.adjust_for_ambient_noise(source, duration=1)
print("[Aider Voice] Ready. Say 'Hey Aider' to start.")

while True:
    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        text = recognizer.recognize_google(audio).lower()  # Using Google for speed on old hardware (or switch to OpenAI)
        
        if WAKE_WORD in text:
            command = text.split(WAKE_WORD, 1)[1].strip()
            print(f"[Aider] Wake word detected. Command: {command}")
            
            # TODO: Use pexpect here to send command to running Aider session
            # For now: simple TTS response
            subprocess.run(["espeak-ng", command])
            
            # Future: Automatically interact with Aider
            
    except sr.UnknownValueError:
        pass
    except sr.RequestError as e:
        print(f"STT error: {e}")
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(1)