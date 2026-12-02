devices = ["ClubSport DD+", "CSL Elite Pedals V2", "GT Extreme SW"]
environment = {"app_version": "1.8.0.8", 
               "os": "Windows 11",
                "wheel_base": "ClubSport DD+", 
                "driver": 491,
}

print(devices[0])  # Output: ClubSport DD+
print(devices[-1])  # Output: GT Extreme SW
print(len(devices))  # Output: 3

# devices.append("ClubSport HANDBRAKE V1.5")
# print(devices)  # Output: ['ClubSport DD+', 'CSL Elite Pedals V2', 'GT Extreme SW', 'ClubSport HANDBRAKE V1.5']

# print("GT Extreme SW" in devices)  # Output: True
# print("Podium DD1" in devices)  # Output: False

print(environment["os"])  # Output: Windows 11
print(environment.get("firmware", "N/A"))  # Output: N/A

environment["firmware"] = "1.7.3.2"
environment["os"] = "Windows 10"

print("firmware" in environment)  # Output: True

for key, value in environment.items():
    print(f" {key}: {value} ")

    # if field not in ticket:
    #     print(f"FiTS-768 - IMCOMPLETE - MISSING - {field}")
    # elif ticket[field] == "":
    #     print(f"FiTS-768 - IMCOMPLETE - EMPTY - {field}")
    # else:
    #     print(f"FITS-768 - COMPLETE")