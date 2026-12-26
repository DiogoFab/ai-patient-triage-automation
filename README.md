Patient Triage Automation

A Python automation script that reads incoming patient messages, uses the Google Gemini API to classify urgency and intent, saves the structured data into a SQLite database, and organizes the files into folders.

Why I built this

Clinics receive a lot of unstructured messages from patients every day—ranging from simple scheduling requests to actual medical emergencies. Reading and sorting these manually takes time and can delay urgent cases. I built this project to automate the initial triage step using structured LLM outputs and local file routing.

Tech Stack

• Python 3.10+
• Google GenAI SDK (for JSON classification)
• SQLite + Peewee ORM (for data persistence)
• pathlib (for file system operations)
• python-dotenv (for environment variables)

How it works

1. Reads incoming files: Scans the messages_inbox/ directory for .txt files.
2. Extracts structured data: Sends the message text to Gemini and enforces a JSON response containing patient_name, intent, priority (1 to 5), and a short summary.
3. Saves to database: Inserts the record into triage.db using Peewee's get_or_create() to avoid duplicate entries if a file is reprocessed.
4. Routes the files: Moves the .txt file to processed_messages/<intent>/. If the API fails or returns an error, the file is moved to failed_messages/ instead of breaking the loop.

Example Output

Given a message like:
"Hi, my name is John Smith. I've been having severe chest pain and shortness of breath for the past 20 minutes."
The script extracts:
json
{
  "patient_name": "John Smith",
  "intent": "Medical_Urgency",
  "priority": 5,
  "summary": "John Smith reports severe chest pain and shortness of breath for 20 minutes."
}

Project Layout

Mostrar código

Setup & Running

1. Clone the repobash
git clone https://github.com/DiogoFab/ai-patient-triage-automation.git
cd ai-patient-triage-automation

2. Install dependenciesbash
pip install -r requirements.txt

3. Set up your API key
Copy .env.example to .env and add your Google AI Studio key:env
GEMINI_API_KEY=your_api_key_here

4. Run the script
Make sure there are .txt files inside messages_inbox/, then run:bash
python main.py

Next Steps

• Replace time.sleep(4) with proper async rate limiting (asyncio).
• Send an instant alert (webhook/email) whenever a priority: 5 message comes in.
• Add a simple FastAPI endpoint to view the triaged records.
