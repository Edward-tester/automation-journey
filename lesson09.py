# with open("report.txt", "w", encoding="utf-8") as file: #file ghi
#     file.write("=== Ticket Report ===\n")
#     file.write("Fields: COMPLETE\n")

# with open("report.txt", "r", encoding="utf-8") as file: #file đọc
#     content = file.read()
# print(content)

# import json
# import csv

# with open("data/tickets.json", "r", encoding="utf-8") as file:
#     tickets = json.load(file)

# print(type(tickets))
# print(tickets[0]["id"])

# with open("data/versions.csv", "r", encoding="utf-8") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row["installed"], row["latest"])

import json

with open("data/tickets.json", "r", encoding="utf-8") as file:
    tickets = json.load(file)

print(type(tickets))
print(len(tickets))

for ticket in tickets:
    print(ticket["id"])