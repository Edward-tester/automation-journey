ticket_id = "PW-246"
actual_cpu_usage = 4.9, 5, 5.1, 19.9, 20, 31.5
pass_threshold = 5
fail_threshold = 20
reproducible_threshold = 0.5
reproduced_count = 3, 5, 7
total_attempts = 10
for count in reproduced_count:
    repro_rate = count / total_attempts
    print(f"--- Scenario: reproduced {count}/{total_attempts} ({repro_rate:.1%}) ---")

    for cpu in actual_cpu_usage:
        if cpu < pass_threshold:
            print(f"{ticket_id} - CPU {cpu}% - Result: PASS")
        elif pass_threshold <= cpu < fail_threshold:
            print(f"{ticket_id} - CPU {cpu}% - Result: WARNING")
        elif cpu >= fail_threshold and repro_rate < reproducible_threshold:
            print(f"{ticket_id} - CPU {cpu}% - Result: FAIL -  Intermittent")
        else:
            print(f"{ticket_id} - CPU {cpu}% - Result: FAIL - Reproducible")


