from audio import listen, speak
from nlp import get_intent, generate_response
from modules.email_module import send_email
from modules.reminder_module import add_reminder, get_reminders
from modules.search_module import do_search
import time
import webbrowser

def main():
    speak("Hello! I am your AI assistant. How can I help you today?")
    while True:
        command = listen()
        if not command:
            continue
            
        if "exit" in command or "stop" in command or "quit" in command:
            speak("Goodbye!")
            break
            
        intent_data = get_intent(command)
        intent = intent_data.get("intent")
        
        if intent == "send_email":
            speak("I will help you send an email. Please configure credentials in the script to actually send.")
            # send_email('your_email@gmail.com', 'your_password', 'recipient_email@gmail.com', 'Subject', 'Body')
        elif intent == "set_reminder":
            speak("What should I remind you about?")
            task_desc = listen()
            if task_desc:
                result = add_reminder(task_desc)
                speak(result)
            else:
                speak("I didn't catch that. Reminder cancelled.")
        elif intent == "search":
            query = intent_data.get("parameters", {}).get("query", "")
            if query:
                speak(f"Searching...")
                result = do_search(query)
                speak(result)
            else:
                speak("What would you like me to search for?")
                query = listen()
                if query:
                    result = do_search(query)
                    speak(result)
                else:
                    speak("I didn't catch that.")
        elif intent == "open_website":
            query = intent_data.get("parameters", {}).get("query", "")
            # strip filler words
            website = query.replace("open", "").replace("for me", "").replace("can you", "").strip()
            # remove spaces to guess url
            website_url = website.replace(" ", "")
            if website_url:
                speak(f"Opening {website}.")
                webbrowser.open(f"https://www.{website_url}.com")
            else:
                speak("What website would you like to open?")
        elif intent == "small_talk":
            reply = intent_data.get("parameters", {}).get("reply", "Hello!")
            speak(reply)
        else:
            response = generate_response(f"Keep it short and respond naturally to this user statement: {command}")
            speak(response)
            
        time.sleep(0.5)

if __name__ == "__main__":
    main()
