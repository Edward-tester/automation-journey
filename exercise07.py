test_cases = [
    {"installed": "1.9.2.3", "latest": "1.9.2.4"},
    {"installed": "1.10.0", "latest": "1.9.5"},
    {"installed": "1.8.0.8", "latest": "1.8.0.8"},
    {"installed": " 1.7.1.1 ", "latest": "1.8.0.3"},
    {"installed": "v1.2", "latest": "1.3"},
]
def parse_version(version_text):
    parts = version_text.strip().split(".")
    numbers = []
    for part in parts:
        numbers.append(int(part))
    return numbers

def check_update(installed_version, latest_version):
    try:
        installed = parse_version(installed_version)
        latest = parse_version(latest_version)
    except ValueError as error:
        return f"INVALID VERSION: {error}"
        pass #case vẫn chạy tiếp, không in ra lỗi, chỉ bỏ qua case đó

    if latest > installed:
        return "UPDATE AVAILABLE"
    elif latest < installed:
        return "INSTALLED IS NEWER"
    else:
        return "UP TO DATE"

for case in test_cases:
    result = check_update(case["installed"], case["latest"])
    print(f"{case['installed'].strip()} -> {case['latest']}: {result}")
