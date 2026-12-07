import json
import sys
from datetime import datetime
from version_util import check_update
from ticket_util import find_missing_fields

required_fields = ["app_version", "os", "device", "firmware", "repro_rate"]
report_line = []

try:
    with open("data/tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)
except FileNotFoundError:
    print("ERROR: Data file not found: data/tickets.json")
    sys.exit(1)

generated_at = datetime.now().strftime("%Y-%m-%d %H:%M")
complete_count = 0

report_line.append(f"=== Ticket Report ===")
report_line.append(f"Generated: {generated_at}")

for ticket in tickets:
    report_line.append(f"--- {ticket['id']} ---")
    
    missing = find_missing_fields(ticket, required_fields)
    if missing:
        report_line.append(f"Fields: INCOMPLETE - Missing: {missing}")
    else:
        report_line.append(f"Fields: COMPLETE")
        complete_count += 1

    installed = ticket.get("firmware", "")
    latest = ticket.get("latest_firmware", "")
    if installed and latest:
        status = check_update(installed, latest)
        report_line.append(f"Firmware {installed} -> {latest}: {status}")

report_line.append(f"Summary: {complete_count}/{len(tickets)} tickets complete.")

report_text = "\n".join(report_line)

print(report_text)

with open("reports/ticket_report.txt", "w", encoding="utf-8") as file:
    file.write(report_text)
print("\nReport saved to reports/ticket_report.txt")

