progress_readings = [0, 45, 45, 70, 70, 100]
max_checks = 10
completed_percent = 100
stuck_limit = 3

check_index = 0
update_completed = False
progress_stuck = False
previous_progress = None
unchanged_count = 0

while check_index < max_checks and check_index < len(progress_readings):
    current_progress = progress_readings[check_index]
    print(f"Check {check_index + 1}: {current_progress}% ---")
    
    if current_progress >= completed_percent:
        update_completed = True
        break

    if current_progress == previous_progress:
        unchanged_count = unchanged_count + 1
    else:
        unchanged_count = 0
    if unchanged_count >= stuck_limit:
        progress_stuck = True
        break
    previous_progress = current_progress
    check_index += 1

if update_completed:
    print(f"PASS - Update completed after {check_index + 1} checks.")
elif progress_stuck:
    print(f"FAIL - Progress stuck at {current_progress}%")
else:
    print(f"FAIL - Timeout after {check_index } checks.")