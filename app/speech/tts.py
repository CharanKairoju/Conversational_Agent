# app/speech/tts.py
import sounddevice as sd
import numpy as np
import torch
from kokoro import KPipeline

# Initialize pipeline once
_tts_pipeline = KPipeline(lang_code='a')  # American English
_voice = "af_heart"

def speak(text):
    """
    Speak the given text using Kokoro TTS and play it out loud.
    Converts Torch tensors to NumPy arrays automatically.
    """
    try:
        generator = _tts_pipeline(text, voice=_voice)
        for i, (gs, ps, audio) in enumerate(generator):
            if audio is not None:
                # Convert Tensor -> NumPy if needed
                if isinstance(audio, torch.Tensor):
                    audio = audio.detach().cpu().numpy()
                # Play audio chunk
                sd.play(audio, samplerate=24000)  # Kokoro uses 24kHz
                sd.wait()
            # Remove verbose chunk logging
            # print(f"[TTS] Played chunk {i}")
    except Exception as e:
        print("[TTS] Error:", e)
