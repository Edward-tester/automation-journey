
# import time

# progress_readings = [0, 20, 45, 70, 90, 100]
# max_checks = 3
# poll_interval_seconds = 1

# elapsed_seconds = 0
# device_detected = False

# for progress in progress_readings:  
#     print(f"--- Progress: {progress}% ---")
# while elapsed_seconds < max_checks * poll_interval_seconds:
#     print(f"Checking device ... {elapsed_seconds}s")
#     if elapsed_seconds in progress_readings:
#         device_detected = True
#         print(f"Device detected at {elapsed_seconds}s!")
#         break
#     time.sleep(poll_interval_seconds)
#     elapsed_seconds += poll_interval_seconds

# devices = ["ClubSport DD+", "CSL Elite Pedals V2", "GT Extreme SW"]
# required_fields = ["app_version", "os", "device", "firmware", "repro_rate"]
# environment = {"app_version": "1.8.0.8", 
#                "os": "Windows 11",
#                 "wheel_base": "ClubSport DD+", 
#                 "driver": 491 ,
# }
# print(environment["os"])  # Output: Windows 11
# print(environment.get("firmware", "N/A"))  # Output: N/A

# environment["firmware"] = ""
# environment["os"] = "Windows 10"

# print("firmware" in environment)  # Output: True

# for key, value in environment.items():
#     print(f" {key}: {value} ")

# if key not in required_fields:
#         print(f"{key}: {value} - INVALID")

# ticket = {"id": "FITS-768", "os": "Windows 10"}

# # Thí nghiệm A: [] và .get()
# print(ticket.get("firmware")) #None
# print(ticket.get("firmware", "N/A")) #N/A
# print(ticket["firmware"]) #lỗi vì khai báo sai key, không có key firmware trong ticket


# # Thí nghiệm B: in với dictionary
# print("os" in ticket) #True vì in kiểm tra key chứ không phải value
# print("Windows 10" in ticket)#False vì in kiểm tra key chứ không phải value
# print("Windows 10" in ticket.values()) #True vì kiểm tra value trong dictionary

#Common Mistakes:
# def bad_classify(cpu):
#     print("PASS")
# result = bad_classify(3)
# print(result)  # Output: None,bởi vì hàm bad_classify không có return statement, nên mặc định trả về None.

# Knownedge Check Lesson 06:
# def add_one(number):
#     return number + 1

# def print_one(number):
#     print(number + 1)

# a = add_one(5)
# b = print_one(5)
# print(a)
# print(b) #Vì print_one không có return statement, nên mặc định trả về None, do đó b sẽ là None.
# print(add_one(add_one(1))) #dòng cuối cùng in ra 3, vì add_one(1) trả về 2, và add_one(2) trả về 3.

# Knownedge Check Lesson 07:
from exercise07 import parse_version


print("1.10" > "1.9")
print(parse_version("1.10") > parse_version("1.9"))
print("win" in "Windows 11")
print("win" in "Windows 11".lower())
print(" 5 " == "5")
print(int(" 5 ") == 5)