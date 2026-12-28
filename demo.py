# Guide Buddy demo
# This is a very simple demo of the voice message.
# It is not real AI. In the real app, the camera and AI would find the bus number and the door.

def make_message(bus_number, door_side, minutes):
    # if the bus is here now, tell the person which side the door is on
    if minutes == 0:
        message = "Bus " + str(bus_number) + " is arriving. The door is on your " + door_side + "."
    # if the bus is not here yet, tell the person how many minutes to wait
    else:
        message = "Bus " + str(bus_number) + " arrives in " + str(minutes) + " minutes."
    return message

# try two examples
print(make_message(12, "right", 2))
print(make_message(12, "right", 0))
