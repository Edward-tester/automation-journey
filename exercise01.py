ticket_id = "PW-246"
process_name = "PitwallClient.WS"                  # chép đúng từng ký tự từ ticket
actual_cpu_usage = 31.5               # giá trị đo được
expected_max_cpu_usage = 5          # ngưỡng mong đợi
reproduced_count = 3                # số lần tái hiện được
total_attempts = 10                  # tổng số lần thử

repro_rate = reproduced_count / total_attempts

print(type(repro_rate))
print(f"Expected: {ticket_id} - {process_name} - CPU {actual_cpu_usage}% "
      f"(expected < {expected_max_cpu_usage}%) - Repro rate: {repro_rate:.1%}")
print(f"Actual: {ticket_id} - {process_name} - CPU {actual_cpu_usage}% "
      f"(expected < {expected_max_cpu_usage}%) - Repro rate: {repro_rate:.1%}")