## Python AI Virtual Assistant 🎙️🤖

A flexible, locally-run Python virtual assistant that uses voice recognition to understand your commands and automates daily tasks such as sending emails, setting reminders, searching the web, and launching websites.

### 🌟 Features
* **Speech-to-Text**: Listens to your microphone and converts voice into actionable text commands.
* **Text-to-Speech**: Responds back to you naturally using your system's built-in voice.
* **Smart Modules**:
  * **Email Automation**: Automatically send emails securely using standard Gmail SMTP.
  * **Reminders**: Ask the assistant to remember tasks, saving them safely to a local `json` database.
  * **Web Searching**: Directly questions Wikipedia and reads you the knowledge summaries.
  * **Browser Navigation**: Just say "open youtube" or "open spotify" and it will open your default web browser to the correct site.
* **NLP Ready**: Contains a built-in skeleton for Google Gemini AI. Just drop in your API key to replace the keyword-matching logic with a powerful Large Language Model!

### 📥 Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/virtual-assistant.git
   cd virtual-assistant
   ```

2. **Install the Requirements**
   Ensure you have Python 3 installed. Then run:
   ```bash
   pip install -r requirements.txt
   ```
   *Note for Windows users:* If you struggle to get `pyaudio` installed through standard pip, try running `pip install pipwin` followed by `pipwin install pyaudio`.

3. **Configure API Keys (Optional but Recommended)**
   If you want to use the Google Gemini LLM for conversational responses instead of the fallback keyword engine, set your API key as an environment variable in your terminal before running:
   ```bash
   export GEMINI_API_KEY="your_api_key_here"  # Mac/Linux
   set GEMINI_API_KEY="your_api_key_here"      # Windows
   ```

4. **Configure Email (Optional)**
   To use the email module, you will need to open `main.py` and supply your SMTP sender email and app password inside the `send_email()` function call under the email intent block.

### 🚀 Usage

Run the main file from the command line:

```bash
python main.py
```

Wait until it prints **`Listening...`** and then try speaking!
* *"Send an email"*
* *"Search for the history of Python"*
* *"Remind me to feed the cat"*
* *"Open Netflix"*
* *"Stop"* (to quit the assistant)

