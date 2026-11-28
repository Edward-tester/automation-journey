expected_firmware = "2.12.3.2"
actual_firmware = "2.12.3.1"

if actual_firmware == expected_firmware:
    print("PASS")
else:
    print(f"FAIL - expected {expected_firmware}, got {actual_firmware}")