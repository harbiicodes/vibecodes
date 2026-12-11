color = input("Warning color: ").lower()

if color == "yellow":
    print("Advisory")
    print("Flooding is Possible")
elif color == "orange":
    print("Alert")
    print("Flooding is Threatening")
elif color == "red":
    print("Emergency")
    print("Flooding is Severe")