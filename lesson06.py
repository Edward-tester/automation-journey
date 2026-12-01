#How it works:
def calculate_repro_rate(reproduced_count, total_attempts):
    return reproduced_count / total_attempts

rate = calculate_repro_rate(3, 10)
print(f"{rate:.1%}")  # 30.0%
print(f"{calculate_repro_rate(7, 10):.1%}")  # 70.0%


#Practical Example: Classifying CPU Usage
def classify_cpu(cpu_usage, pass_threshold=5, fail_threshold=20):
    if cpu_usage < pass_threshold:
        return "PASS"
    elif cpu_usage < fail_threshold:
        return "WARNING"
    else:
        return "FAIL"

for cpu in [4.9, 5, 20, 31.5]:
    result = classify_cpu(cpu)
    print(f"CPU {cpu}% - Result: {result}")

print(classify_cpu(4, pass_threshold=3))  # WARNING

