import whisper
import tempfile
import soundfile as sf

model = whisper.load_model("base")

def transcribe_audio(audio_file):
    """
    Accepts an audio file uploaded via Streamlit and returns transcribed text.
    """
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        data, sr = sf.read(audio_file)
        sf.write(tmp.name, data, sr)

        result = model.transcribe(tmp.name)
        return result["text"]
