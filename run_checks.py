from version_util import check_update
from ticket_util import find_missing_fields
from datetime import datetime
import json

required_fields = ["app_version", "os", "device", "firmware", "repro_rate"]
ticket = {
    "id": "FSP-666",
    "app_version": "1.8.0.3",
    "os": "Windows 11",
    "device": "ClubSport DD+",
    "firmware": "1.7.1.4",
    "repro_rate": "3/3",
    "latest_firmware": "1.8.0.3",
}

missing = find_missing_fields(ticket, required_fields)
update_status = check_update(ticket["firmware"], ticket["latest_firmware"])
generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")

print(f"=== Ticket Report: {ticket['id']} ===")
print(f"Generated: {generated_at}")
if missing:
    print(f"Fields: INCOMPLETE - Missing: {missing}")
else:
    print("Fields: COMPLETE")
print(f"Firmware {ticket['firmware']} -> {ticket['latest_firmware']}: {update_status}")
print("=== Raw ticket data ===")
print(json.dumps(ticket, indent=2))