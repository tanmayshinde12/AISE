# Vacuum Cleaner Agent using Simple Reflex Agent

def get_environment():
    print("Enter the initial state for each room (Dirty / Clean).")
    state_a = input("Room A state (Dirty/Clean): ").strip().capitalize()
    state_b = input("Room B state (Dirty/Clean): ").strip().capitalize()

    if state_a not in ("Dirty", "Clean"):
        print("Invalid state for Room A. Defaulting to Dirty.")
        state_a = "Dirty"
    if state_b not in ("Dirty", "Clean"):
        print("Invalid state for Room B. Defaulting to Dirty.")
        state_b = "Dirty"

    return {"A": state_a, "B": state_b}


def get_start_location():
    loc = input("Enter starting location (A/B): ").strip().upper()
    if loc not in ("A", "B"):
        print("Invalid location. Defaulting to A.")
        loc = "A"
    return loc


environment = get_environment()
location = get_start_location()

while True:
    print("\nCurrent Location:", location)
    print("Environment:", environment)

    if environment[location] == "Dirty":
        print("Action: SUCK")
        environment[location] = "Clean"

    elif location == "A":
        print("Action: MOVE RIGHT")
        location = "B"

    elif location == "B":
        print("Action: MOVE LEFT")
        location = "A"

    if environment["A"] == "Clean" and environment["B"] == "Clean":
        print("\nAll rooms are clean.")
        print("Task Completed.")
        break
