# HR/IT Helpdesk Voice Agent

An AI-powered helpdesk assistant designed to handle common HR and IT support queries using both text and voice interfaces.

## Features
- **Intent Classification:** Routes queries to HR (leave policy, payroll, onboarding) or IT (password reset, VPN, software access).
- **Voice Interface:** Speech-to-Text (STT) input and Text-to-Speech (TTS) output support.
- **Automated Ticketing:** Generates a mock ticket ID for unresolved or escalated issues.
- **Fallback Mode:** Runs cleanly in text mode if microphone/audio dependencies are unavailable.

## Tech Stack
- **Language:** Python 3.9+
- **Voice Libraries:** `SpeechRecognition`, `pyttsx3` (optional for audio output)

## Setup & Usage
```bash
git clone [https://github.com/DWarapureddi/hr-it-helpdesk-agent.git](https://github.com/DWarapureddi/hr-it-helpdesk-agent.git)
cd hr-it-helpdesk-agent
pip install -r requirements.txt
python agent.py
