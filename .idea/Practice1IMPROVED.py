# Create a list, where each item in the list is a dictionary representing a person.
people = [
    {
        "name": "Michael",
        "age": 25,
        "grade": 2.2,
        "has_research_methods": True  # This person's boolean
    },
    {
        "name": "Natalie",
        "age": 30,
        "grade": 3.0,
        "has_research_methods": False # This person's boolean
    },
    {
        "name": "Simon",
        "age": 30,
        "grade": 2.1,
        "has_research_methods": True  # This person's boolean
    }
]

# A single loop to process everyone in the list
for person in people:
    # Print the basic info, accessing data using dictionary keys
    print(f"My name is {person['name']}, I am {person['age']} years old, and my average grade is {person['grade']}.")

    # Check the boolean for the current person in the loop
    if person['has_research_methods']:
        print(f"I have taken a research methods course and am good at statistics. ✅")
    else:
        print(f"I have not taken a research methods course and am not good at statistics. ❌")

    print("-" * 20) # Add a separator