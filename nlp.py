import os
try:
    import google.generativeai as genai
    HAS_GENAI = True
except ImportError:
    HAS_GENAI = False

api_key = os.environ.get("GEMINI_API_KEY", "")
model = None

if HAS_GENAI and api_key:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-1.5-flash')

def get_intent(command: str) -> dict:
    """Determine the user's intent. Falls back to keywords if API is unavailable."""
    command = command.lower()
    
    if "email" in command or "send an email" in command:
        return {"intent": "send_email", "parameters": {}}
    elif "remind" in command or "reminder" in command:
        return {"intent": "set_reminder", "parameters": {}}
    elif "search" in command or "what is" in command or "who is" in command:
        return {"intent": "search", "parameters": {"query": command}}
    elif "open" in command:
        return {"intent": "open_website", "parameters": {"query": command}}
    elif "how are you" in command or "how r u" in command:
        return {"intent": "small_talk", "parameters": {"reply": "I am operating at full capacity! I am just a simple keyword bot right now until you add an API key."}}
    
    return {"intent": "unknown", "parameters": {}}

def generate_response(prompt: str) -> str:
    """Generate a conversational response."""
    if model:
        try:
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Error connecting to AI: {e}"
    
    return "I heard you, but I do not have my LLM configured yet to generate a complex response."
