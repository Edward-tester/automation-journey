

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

    if latest > installed:
        return "UPDATE AVAILABLE"
    elif latest < installed:
        return "INSTALLED IS NEWER" 
    else:
        return "UP TO DATE"

if __name__ == "__main__":
    test_cases = [
        {"installed": "1.9.2.3", "latest": "1.9.2.4"},
        {"installed": "1.9.2.4", "latest": "1.9.2.3"},
        {"installed": "1.9.2.4", "latest": "1.9.2.4"}
    ]
    for case in test_cases:
        result = check_update(case["installed"], case["latest"])
        print(f"{case['installed'].strip()} -> {case['latest']}: {result}")