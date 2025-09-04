# The list of athlete data
athletes_thoughts = [
    {
        "name": "Michael Smith",
        "thought": "I'm not good enough. I think i'm too fat",
        "framing": "negative"

    },
    {
        "name": "Daniel Martin",
        "thought": "nobody is better than me",
        "framing": "positive"

    },
    {
        "name": "Simon Cheesman",
        "thought": "Lets see how tomorrow goes",
        "framing": "negative"
    },
    {
        "name": "Shaun Andrews",
        "thought": "I'm really tired and not fast enough",
        "framing": "negative"
    }
]

# STAGE 1: Process the data and BUILD the coaching_plan list
# =============================================================

# 1. Create an EMPTY list BEFORE the loop
coaching_plan = []

# 2. Loop through the original thoughts
for player in athletes_thoughts:

    # 3. Find the negative ones
    if player["framing"] == "negative":
        # 4. Create a new dictionary for the plan
        new_coaching_point = {
            "name": player["name"],
            "original_thought": player["thought"],
            "coaching_point": "Lets discuss how to frame this from a challenge to an opportunity"
        }

        # 5. ADD the new dictionary to the list
        coaching_plan.append(new_coaching_point)

# STAGE 2: REPORT the results from the newly built list
# =============================================================

# 6. Now that the first loop is finished, print a title
print("\n--- Weekly Cognitive Coaching Plan ---")

# 7. Loop through the coaching_plan list and print the results
for item in coaching_plan:
    print(f"Athlete: {item['name']}")
    print(f"Original Thought: {item['original_thought']}")
    print(f"Coaching Point: {item['coaching_point']}")
    print("---")