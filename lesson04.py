import time

max_wait_time = 10 
poll_interval_seconds = 1
simulated_detect_at = 4

elapsed_seconds = 0
device_detected = False

# connected_devices = ["ClubSport DD+", "", "CSL Elite Pedals V2", "", "ClubSport HANDBRACKE V1.5"]
# for device in connected_devices:
#     if device == "":
#         continue
#     print(f"Checking firmware of: {device}")
    
while elapsed_seconds < max_wait_time:
    print(f"Checking device ... {elapsed_seconds}s")
    if elapsed_seconds == simulated_detect_at:
        device_detected = True
        print("Device detected!")
        break
    time.sleep(poll_interval_seconds)
    elapsed_seconds += poll_interval_seconds

if device_detected:
    print(f"Pass - Device detected in {elapsed_seconds}s")
else:
    print(f"Fail - Device not detected after {max_wait_time}s")

