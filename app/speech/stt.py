# app/speech/stt.py
import sounddevice as sd
import queue
from faster_whisper import WhisperModel

audio_q = queue.Queue()
model = None
stream = None

def init(model_size="small", device="cuda"):
    global model, stream
    print(f"[STT] Loading faster-whisper model: {model_size} on {device}...")
    model = WhisperModel(model_size, device=device)
    print("[STT] Model loaded successfully on", device)

    def callback(indata, frames, time, status):
        if status:
            print(status)
        audio_q.put(bytes(indata))

    stream = sd.RawInputStream(
        samplerate=16000,
        blocksize=4000,
        dtype="int16",
        channels=1,
        callback=callback,
    )
    stream.start()
    print("[STT] Listening...")

def listen(min_conf=0.0):
    """Yield transcribed text above a confidence threshold."""
    while True:
        data = audio_q.get()
        if not data:
            continue

        segments, _ = model.transcribe(data, beam_size=1)
        for segment in segments:
            text = segment.text.strip()
            conf = 1 - segment.no_speech_prob
            print(f"[DEBUG] Transcribed: {text} (conf={conf:.2f})")
            if text and conf >= min_conf:
                yield text

def shutdown():
    if stream:
        stream.stop()
        stream.close()
    print("[STT] Shutdown complete (sounddevice handles cleanup).")
