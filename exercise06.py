required_fields = ["app_version", "os", "device", "firmware", "repro_rate"]

tickets = [
    {"id": "FITS-768", "app_version": "1.7.1.1", "os": "Windows 11", "device": "GT Extreme SW"},
    {"id": "FITS-819", "app_version": "1.8.0.8", "os": "Windows 11", "device": "ClubSport DD+",
     "firmware": "1.4.0.2", "repro_rate": "3/3"},
    {"id": "PW-246", "app_version": "1.0.5", "os": "Windows 11", "device": "PC",
     "firmware": "", "repro_rate": "random"},
     {"id": "FITS-819", "app_version": "1.8.0.10", "os": "Windows 10", "device": "ClubSport DD",
          "firmware": "1.6.0.3", "repro_rate": "7/7"},
]

def find_missing_fields(ticket, required_fields):
    missing_fields = []
    for field in required_fields:
        if field not in ticket or ticket[field] == "":
            missing_fields.append(field)
    return missing_fields

complete_count = 0 #Dòng tăng biến complete_count được sử dụng để đếm số lượng ticket hoàn chỉnh trong danh sách tickets. Biến này được khởi tạo bằng 0 trước khi bắt đầu kiểm tra từng ticket.

for ticket in tickets:
    missing = find_missing_fields(ticket, required_fields)
    if missing:
        print(f"{ticket['id']} - INCOMPLETE - Missing: {missing}")
    else:
        print(f"{ticket['id']} - COMPLETE")
        complete_count += 1 #Số ticket đầy đủ được tính bằng biến complete_count, và được tăng lên 1 mỗi khi một ticket hoàn chỉnh được tìm thấy trong danh sách tickets.

print(f"Summary: {complete_count}/{len(tickets)} tickets complete.") #Tổng số ticket lấy được từ danh sách tickets, và số lượng ticket hoàn chỉnh được tính bằng biến complete_count.


