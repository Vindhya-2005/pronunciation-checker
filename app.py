import streamlit as st
from modules.asr import transcribe_audio
from modules.tts import generate_speech_espeak
from modules.scoring import score_pronunciation
from modules.utils import clean_text
from modules.pronunciation_cmu import get_cmu_sentence_pronunciation
from modules.phoneme_explain import explain_phoneme


st.title("Pronunciation Training & Evaluation")


target_text = st.text_input("Enter the target word/sentence to compare against")

if target_text.strip():
    cmu_pron = get_cmu_sentence_pronunciation(target_text)
    st.subheader("Pronunciation Guide (CMU ARPAbet)")
    st.write(cmu_pron)

    with st.expander("Phoneme Breakdown"):
        phonemes = cmu_pron.split()
        for p in phonemes:
            st.markdown(f"**{p}** → {explain_phoneme(p)}")
    
    with st.expander("What do these pronunciation symbols mean?"):
        st.markdown("""
### Understanding CMU ARPAbet Pronunciation
CMU uses **phonemes** — sound units — to show how words are pronounced.

Example:  
`HH AH0 L OW1` → **hello**

Here’s how to read them:

---

###  **1. Consonant Sounds**
| Phoneme | Sound Like | Example |
|--------|-------------|---------|
| **HH** | h           | *hello* |
| **L**  | l           | *love* |
| **R**  | r           | *red* |
| **Y**  | y           | *you* |

---

###  **2. Vowel Sounds**
| Phoneme | Sound Like | Example |
|--------|-------------|---------|
| **AH** | uh          | *but* |
| **OW** | oh          | *go* |
| **AW** | ow          | *now* |
| **AA** | aa          | *father* |
| **UW** | oo          | *you* |

---

###  **3. Stress Marks**
ARPAbet vowels end with **0, 1, or 2**:

- **1 = Primary stress** (strongest)  
- **2 = Secondary stress**  
- **0 = No stress**

Example:  
`OW1` → stressed “oh” sound.

---

###  Summary
Your guide:  
 Breaks text into phonemes  
 Shows vowel stress  
 Helps learn exact English pronunciation  

If you want, I can also add audio playback of each phoneme!
        """)

audio_file = st.file_uploader(
    "Upload spoken audio (WAV/MP3)",
    type=["wav", "mp3"]
)

if audio_file is not None:
    st.audio(audio_file)

if st.button("Transcribe & Evaluate"):
    if audio_file is None:
        st.warning("Please upload an audio file first.")
    elif target_text.strip() == "":
        st.warning("Please enter the target text.")
    else:
        with st.spinner("Transcribing..."):
            recognized_text = transcribe_audio(audio_file)

        st.subheader("Recognized Speech")
        st.write(recognized_text)

        score = score_pronunciation(target_text, recognized_text)
        st.subheader(f"Pronunciation Score: {score}%")

        if score > 85:
            st.success("Excellent pronunciation!")
        elif score > 60:
            st.info("Good attempt, but can improve.")
        else:
            st.error("Needs improvement.")
