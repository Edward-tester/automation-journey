required_fields = ["app_version", "os", "device", "firmware", "repro_rate"]
ticket = {
    "id": "FITS-768",
    "app_version": "1.7.1.1",
    "os": "Windows 10",
    "device": "GT Extreme SW",
    "firmware": "",
    "repro_rate": "",
}

missing_fields = []

for field in required_fields:
    if field not in ticket or ticket[field] == "":
        missing_fields.append(field)
if missing_fields == []:
    print(f"{ticket['id']} - COMPLETE")
else:
    print(f"{ticket['id']} - INCOMPLETE - Missing: {missing_fields}")

print(ticket["id"]) 

ticket["firmware"] = "1.4.0.3"
ticket["repro_rate"] = "3/3"

for key, value in ticket.items():
    print(f" {key}: {value} ")
    if ticket[key] == "":
        print(f"{ticket['id']} - INCOMPLETE - EMPTY - {key}")