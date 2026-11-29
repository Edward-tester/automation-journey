progress_readings = [0, 20, 45, 70, 90, 100]
max_checks = 10
completed_percent = 100

check_index = 0
update_completed = False

while check_index < max_checks and check_index < len(progress_readings):
    current_progress = progress_readings[check_index]
    print(f"Check {check_index + 1}: {current_progress}% ---")
    
    if current_progress >= completed_percent:
        update_completed = True
        print(f"Update completed at {current_progress}%!")
        break
    
    check_index += 1

if update_completed:
    print(f"PASS - Update completed after {check_index + 1} checks.")
else:
    print(f"FAIL - Timeout after {check_index } checks.")