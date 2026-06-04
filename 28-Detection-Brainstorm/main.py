print("\n===== DETECTION BRAINSTORM =====\n")

# Part 1: Applications of Face/Object Detection
applications = [
    "Face Unlock in Smartphones",
    "Attendance Systems",
    "Autonomous Vehicles",
    "Retail Shop Monitoring",
    "Medical Image Analysis"
]

print("Top 5 Applications of Face/Object Detection:\n")

for i, app in enumerate(applications, start=1):
    print(f"{i}. {app}")

# Part 2: Designed Solution
print("\n" + "=" * 60)
print("AI-BASED SMART PARKING MANAGEMENT SYSTEM")
print("=" * 60)

parking_slots = {
    "A1": "Occupied",
    "A2": "Available",
    "A3": "Occupied",
    "A4": "Available",
    "A5": "Occupied",
    "B1": "Available",
    "B2": "Occupied",
    "B3": "Available"
}

available = 0
occupied = 0

print("\nParking Slot Status:\n")

for slot, status in parking_slots.items():
    print(f"{slot} --> {status}")

    if status == "Available":
        available += 1
    else:
        occupied += 1

print("\n" + "=" * 60)
print("PARKING SUMMARY")
print("=" * 60)

print(f"Available Slots : {available}")
print(f"Occupied Slots  : {occupied}")

if available > 0:
    print("\nParking Available")
else:
    print("\nParking Full")

# Save Report
with open("solution_design.txt", "w", encoding="utf-8") as file:

    file.write("DETECTION BRAINSTORM REPORT\n")
    file.write("=" * 60 + "\n\n")

    file.write("TOP 5 APPLICATIONS OF FACE/OBJECT DETECTION\n\n")

    for i, app in enumerate(applications, start=1):
        file.write(f"{i}. {app}\n")

    file.write("\n" + "=" * 60 + "\n")
    file.write("DESIGNED SOLUTION\n")
    file.write("=" * 60 + "\n\n")

    file.write("PROJECT: AI-Based Smart Parking Management System\n\n")

    file.write("PROBLEM:\n")
    file.write(
        "Drivers spend significant time searching for parking spaces "
        "in crowded locations.\n\n"
    )

    file.write("INPUT:\n")
    file.write("Parking Slot Data\n\n")

    file.write("PROCESSING:\n")
    file.write(
        "Analyze slot status and identify available and occupied slots.\n\n"
    )

    file.write("OUTPUT:\n")
    file.write(
        f"Available Slots: {available}\n"
        f"Occupied Slots: {occupied}\n\n"
    )

    file.write("SYSTEM DESIGN\n")
    file.write("=" * 60 + "\n\n")

    file.write("+-------------------+\n")
    file.write("| Parking Slot Data |\n")
    file.write("+-------------------+\n")
    file.write("          |\n")
    file.write("          v\n")
    file.write("+-------------------+\n")
    file.write("| Slot Analysis     |\n")
    file.write("+-------------------+\n")
    file.write("          |\n")
    file.write("          v\n")
    file.write("+-------------------+\n")
    file.write("| Availability      |\n")
    file.write("| Detection         |\n")
    file.write("+-------------------+\n")
    file.write("          |\n")
    file.write("          v\n")
    file.write("+-------------------+\n")
    file.write("| Parking Dashboard |\n")
    file.write("+-------------------+\n")

print("\nReport saved as solution_design.txt")
print("Assignment completed successfully.")