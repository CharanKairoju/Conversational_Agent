# 🎙️ Conversational Agent 🤖  

A **real-time conversational AI** that listens, thinks, and talks back — powered by **Whisper STT**, **Ollama LLMs**, and **Kokoro TTS**.  
Built for speed, clarity, and hackability.  

---

## ✨ Features  
- 🗣 **Speech-to-Text (STT):** Low-latency transcription with [faster-whisper](https://github.com/SYSTRAN/faster-whisper).  
- 💡 **AI Agent:** Reasoning + responses powered by [Ollama](https://ollama.com).  
- 🔊 **Text-to-Speech (TTS):** Natural voices with Kokoro.  
- ⚡ **GPU Acceleration:** Runs on CUDA if available.  
- 🛠 **Modular Design:** Swap STT/LLM/TTS engines with minimal changes.  

---

## 📂 Project Structure  

Conversational_Agent/
│
├── app/
│ ├── main.py # Entry point
│ ├── speech/
│ │ ├── stt.py # Speech-to-text (Whisper)
│ │ ├── tts.py # Text-to-speech (Kokoro)
│ │ └── loop.py # Conversational loop
│ └── agent/
│ └── ollama_agent.py # Ollama LLM interface
│
├── requirements.txt
├── README.md
└── .gitignore

---

## 🚀 Getting Started  

### 1. Clone the repo  

git clone https://github.com/CharanKairoju/Conversational_Agent.git
cd Conversational_Agent
2. Install dependencies
bash
Copy code
pip install -r requirements.txt
3. Run the conversational loop
bash
Copy code
python -m app.speech.loop
⚙️ Requirements
Python 3.10+

CUDA 11/12 (for GPU support, optional)

Ollama installed locally → Install guide

🧩 Components
Module	Purpose
stt.py	Listens to microphone and transcribes speech (Whisper)
ollama_agent.py	Sends text to Ollama LLM and gets intelligent responses
tts.py	Converts responses to speech with Kokoro
loop.py	Orchestrates STT → AI → TTS in a continuous loop

📸 Demo (Coming Soon)
🎥 Add a short screen recording or gif of the agent talking.

🔮 Roadmap
 Add memory (conversation history)

 Web interface (Streamlit / FastAPI)

 Multilingual support

 Plug-and-play voice selection

🤝 Contributing
PRs, ideas, and issues are welcome! Open a ticket or drop a PR if you’d like to help.

📜 License
MIT License © 2025 Charan Kairoju





