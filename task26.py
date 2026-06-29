rooms = {"101":"Available","102":"Available"}

room = input("Enter Room Number: ")

if rooms[room] == "Available":
    rooms[room] = "Booked"
    print("Room Booked Successfully")
else:
    print("Room Not Available")
    