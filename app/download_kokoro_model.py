from faster_whisper import WhisperModel

# Use the official Hugging Face repo ID
MODEL_REPO = "hexgrad/Kokoro-82M"

# Initialize model on GPU
whisper_model = WhisperModel(MODEL_REPO, device="cuda")
