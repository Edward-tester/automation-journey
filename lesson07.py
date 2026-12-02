# raw_version = " 1.9.2.3\n"
# os_name = "Windows 11"

# print(raw_version.strip())          #"1.9.2.3" - bỏ khoảng trắng, xuống dòng ở hai đầu
# print(os_name.lower())              # "windows 11" 
# print("Windows" in os_name)         # True - kiểm tra chuỗi con
# print(os_name.startswith("Win"))    # True
# print("1.9.2.3" . split("."))       # ['1', '9', '2', '3']
# print(int("9") + 1)                 # 10 - chuyển chuỗi thành số nguyên và cộng thêm 1

def parse_version(version_text):
    parts = version_text.strip().split(".")
    numbers = []
    for part in parts:
        numbers.append(int(part))
    return numbers

print(parse_version("1.10"))                         #[1, 10]
print(parse_version("1.10") > parse_version("1.9"))  #True - so sánh hai danh sách số nguyên
# print(parse_version("1.10.0.c"))                   #value error - không thể chuyển "c" thành số nguyên

try:
    version = parse_version("1.10.0.c")
    print(f"Parsed version: {version}")
except ValueError as error:
    print(f"Invalid version format: {error}")

print("Chương trình vẫn chạy tiếp")