from pathlib import Path
from ai_services import classify_message
from time import sleep
from models import PatientMessage
import logging

logging.getLogger("google_genai").setLevel(logging.ERROR)

folder = Path("messages_inbox")

for file in folder.glob("*.txt"):
	content = file.read_text(encoding="utf-8")
	result = classify_message(content)
	
	if result is None:
		failed_folder = Path("failed_messages")
		failed_folder.mkdir(parents=True, exist_ok=True)
		folder.replace(failed_folder / file.name)
		logging.warning(f"Moved {file.name} to faled_messages/ due to API error.")
		continue

	PatientMessage.get_or_create(
		filename=file.name,
    	patient=result["patient_name"],
    	intent=result["intent"],
    	priority=result["priority"],
    	summary=result["summary"]
	)
	
	dest_folder = Path("processed_messages") / result["intent"]
	dest_folder.mkdir(parents=True, exist_ok=True)
	file.replace(dest_folder / file.name)
	
	sleep(4)