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
    for individual in athletes:

    # Print the basic info, accessing data using dictionary keys
        print(f"My name is {individual['name']}, my positiion is {individual['position']} , my motivation is {individual['motivation']} , my stress level is {individual['stress_level']}.")

    # Check the boolean for the current person in the loop

        if: individual ['motivation'] <= 2 and athletes ['stress_level'] >= 8:
        then: high_risk = True

        if: individual['high_risk']:
        print(f"{individual[name]}, you have a high risk of burnout. Please make an appointment with your psychologist X")
        else:
        print(f"{individual[name]}, you are a low risk of burnout. Well done for taking care of yourself ✅. ")
