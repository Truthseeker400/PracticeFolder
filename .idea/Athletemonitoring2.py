# You're a sport psychologist tracking the mental state of
# several athletes. You've just collected weekly data on their
# motivation and stress levels. Your task is to write a
# script that analyzes this data to identify athletes who
# might need a follow-up session.

# Create a list named athletes.

athletes = [
    {
        "name": "Michael Smith",
        "position": "FrontRow",
        "motivation": 3,
        "stress_level": 7
    }, # This first one was perfect!

    {
        "name": "Daniel Martin",         # FIX: Changed = to :
        "position": "Fly Half",            # FIX: Changed = to :
        "motivation": 8,                # FIX: Changed = to :
        "stress_level": 9               # FIX: Changed = to :
    },

    {
        "name": "Simon Cheesman",        # FIX: Changed = to :
        "position": "Scrum Half",          # FIX: Changed = to :
        "motivation": 7,                # FIX: Changed = to :
        "stress_level": 7               # FIX: Changed = to :
    },

    {
        "name": "David Mays",            # FIX: Changed = to : and added a comma
        "position": "Hooker",              # FIX: Changed = to : and added a comma
        "motivation": 3,                # FIX: Changed = to : and added a comma
        "stress_level": 7               # FIX: Changed = to :
    }, # FIX: Added a comma to separate this dictionary from the next

    {
        "name": "Shaun Andrews",         # FIX: Changed = to : and added a comma
        "position": "Flanker",             # FIX: Changed = to : and added a comma
        "motivation": 5,                # FIX: Changed = to : and added a comma
        "stress_level": 5               # FIX: Changed = to :
    }, # FIX: Added a comma to separate this dictionary from the next

    {
        "name": "Gary Nesham",           # FIX: Changed = to : and added a comma
        "position": "Full Back",           # FIX: Changed = to : and added a comma
        "motivation": 10,               # FIX: Changed = to : and added a comma
        "stress_level": 2               # FIX: Changed = to :
    }
]

    # Add at least three more athletes here.
    # Make sure you create data that will trigger all three conditions
    # (high-risk, medium-risk, and good state).

    # A single loop to process everyone in the list
# A single loop to process everyone in the list
for individual in athletes:
    # --- All code inside the loop MUST be indented ---

    # Print the basic info for the current athlete
    print(f"Athlete: {individual['name']}, Position: {individual['position']}")

    # Use a single if/elif/else block to check the conditions

    # Condition 1: High Risk (high stress AND low motivation)
    if individual['stress_level'] >= 8 and individual['motivation'] <= 2:
        print(f"Status: 🔴 URGENT FOLLOW-UP REQUIRED. High stress and low motivation detected.\n---")

    # Condition 2: Medium Risk (just high stress)
    elif individual['stress_level'] >= 8:
        print(f"Status: 🟡 Check-in recommended. High stress level detected.\n---")

    # Condition 3: All other cases are low risk
    else:
        print(f"Status: 🟢 Athlete is in a good psychological state.\n---")