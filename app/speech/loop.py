# app/speech/loop.py
import time
from app.speech import stt, tts
import ollama


def generate_response(user_text: str) -> str:
    """Generate concise voice-assistant responses using Ollama."""
    try:
        resp = ollama.chat(
            model="llama2",  # make sure you've pulled this model first
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a real-time voice assistant. "
                        "Rules: Respond in under 2 short sentences. "
                        "Do not repeat the user's input. "
                        "Keep tone natural and conversational."
                    ),
                },
                {"role": "user", "content": user_text},
            ],
        )

        # Debug log: see exactly what Ollama returned
        print("[DEBUG AI RAW]:", resp)

        # Ollama usually returns in resp['message']['content']
        return resp["message"]["content"].strip()
    except Exception as e:
        print(f"[AI] Ollama error: {e}")
        return "Sorry, I couldn't process that."


def main():
    print("[LOOP] Starting conversational loop...")
    try:
        stt.init(model_size="small", device="cuda")  # <-- initialize STT here

        for text in stt.listen(min_conf=0.7):
            if text:
                print(f"[USER]: {text}")


                # Exit command
                if any(kw in text.lower() for kw in ["exit", "bye", "quit", "stop"]):
                    print("[LOOP] Exit command detected. Shutting down...")
                    stt.shutdown()
                    break

                # Generate AI response
                response = generate_response(text)
                print(f"[AI]: {response}")

                # Speak it
                tts.speak(response)
            else:
                time.sleep(0.2)
    except KeyboardInterrupt:
        print("[LOOP] Interrupted by user. Cleaning up...")
        stt.shutdown()
    print("[LOOP] Clean exit.")


if __name__ == "__main__":
    main()
