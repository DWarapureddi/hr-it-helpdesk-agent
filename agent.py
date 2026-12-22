### 2. `agent.py`
```python
import uuid

try:
    import speech_recognition as sr
    import pyttsx3
    VOICE_AVAILABLE = True
except ImportError:
    VOICE_AVAILABLE = False

KNOWLEDGE_BASE = {
    "leave": "HR Policy: Full-time employees get 18 paid leaves and 12 sick leaves annually. Apply via the HR portal.",
    "payroll": "HR Payroll: Salaries are credited on the last working day of every month. Contact payroll@company.com for discrepancies.",
    "onboarding": "HR Onboarding: Complete document verification in the portal within your first 3 days.",
    "password": "IT Support: Use the Self-Service Password Reset portal at https://reset.company.com or raise a ticket.",
    "vpn": "IT Support: Restart the VPN client, check your internet connection, and re-authenticate with MFA.",
    "laptop": "IT Support: Hardware issues require an IT ticket. Please share your asset tag."
}

def speak(text):
    print(f"Agent: {text}")
    if VOICE_AVAILABLE:
        try:
            engine = pyttsx3.init()
            engine.say(text)
            engine.runAndWait()
        except Exception:
            pass

def listen():
    if not VOICE_AVAILABLE:
        return input("You (text): ").strip()
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... (speak your HR/IT query)")
        try:
            audio = recognizer.listen(source, timeout=5)
            query = recognizer.recognize_google(audio)
            print(f"You (voice): {query}")
            return query
        except Exception:
            return input("Could not detect voice. Type your query: ").strip()

def handle_query(query: str) -> dict:
    q = query.lower()
    for keyword, response in KNOWLEDGE_BASE.items():
        if keyword in q:
            category = "HR" if keyword in ["leave", "payroll", "onboarding"] else "IT"
            return {"category": category, "response": response, "escalated": False}
    ticket_id = f"TKT-{str(uuid.uuid4())[:6].upper()}"
    return {
        "category": "Escalation",
        "response": f"I could not find an instant answer. Created ticket {ticket_id} for the helpdesk team.",
        "escalated": True
    }

def main():
    speak("Hello! I am your HR and IT Helpdesk Agent. Say 'exit' to quit.")
    while True:
        query = listen()
        if query.lower() in ["exit", "quit", "bye"]:
            speak("Goodbye! Have a great day.")
            break
        result = handle_query(query)
        speak(result["response"])

if __name__ == "__main__":
    main()
