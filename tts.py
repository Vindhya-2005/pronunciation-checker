import os
import tempfile
import subprocess

def generate_speech_espeak(text):
    """
    Uses eSpeak to generate synthesized audio.
    """
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    command = [
        r"C:\Program Files (x86)\eSpeak\command_line\espeak.exe",
        "-w",
        tmp.name,
        text
    ]
    subprocess.call(command)
    return tmp.name
