attendance = {}

for i in range(3):
    name = input("Enter student name: ")
    status = input("Present/Absent: ")
    attendance[name] = status

print("\nAttendance Report")
for name, status in attendance.items():
    print(name, ":", status)