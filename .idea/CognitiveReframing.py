# Your Task
# Create Two Lists:
#
# First, create the athlete_thoughts list and populate it with at least four dictionaries
# (make sure to include a few with 'Negative' framing).
#
# Second, create a new, empty list called coaching_plan.
#
# First Loop (Process and Filter):
#
# Write a for loop that iterates through your athlete_thoughts list.
#
# Inside the loop, use an if statement to find thoughts where
# the framing is 'Negative'.
#
# If a thought is negative, create a new dictionary for your
# coaching plan. This new dictionary should have three keys:
#
# name: The athlete's name.
#
# original_thought: The negative thought.
#
# coaching_point: A new, constructive string you create. For example: "Discuss how to reframe this from a challenge to an opportunity."
#
# Add this new dictionary to your coaching_plan list.
#
# Second Loop (Report the Plan):
#
# After your first loop is finished, print a title for your report, like --- Weekly Cognitive Coaching Plan ---.
#
# Write a second for loop that iterates through your newly populated coaching_plan list.
#
# Inside this loop, print a formatted summary for each "name"
# the list of athlete data
athletes_thoughts= [

    {
        "name": "Michael Smith",
        "thought": "I'm not good enough. I think i'm too fat",
        "framing": "negative"

    }, # This first one was perfect!

    {
        "name": "Daniel Martin",         # FIX: Changed = to :
        "thought": "nobody is better than me",            # FIX: Changed = to :
        "framing": "positive"             # FIX: Changed = to :

    },

    {
        "name": "Simon Cheesman",        # FIX: Changed = to :
        "thought": "Lets see how tomorrow goes",          # FIX: Changed = to :
        "framing": "negative"              # FIX: Changed = to :
                                        # FIX: Changed = to :
    },

    {
        "name": "David Mays",            # FIX: Changed = to : and added a comma
        "thought": "I'm up for it - can't wait",              # FIX: Changed = to : and added a comma
        "framing": "positive"               # FIX: Changed = to : and added a comma

    }, # FIX: Added a comma to separate this dictionary from the next

    {
        "name": "Shaun Andrews",         # FIX: Changed = to : and added a comma
        "thought": "I'm really tired and not fast enought",             # FIX: Changed = to : and added a comma
        "framing": "negative"               # FIX: Changed = to : and added a comma

    }, # FIX: Added a comma to separate this dictionary from the next

    {
        "name": "Gary Nesham",           # FIX: Changed = to : and added a comma
        "thought": "Tomorrow i will get lucky",           # FIX: Changed = to : and added a comma
        "framing": "positive",

    }   # FIX: Changed = to : and added a comma

    ]


# ... your athletes_thoughts list is defined up here ...

# A single loop to find and report on negative thoughts
for player in athletes_thoughts:
    # Everything inside the 'for' loop is indented once

    # Check if the current player's thought is negative
    if player["framing"] == "negative":
        # Everything inside the 'if' statement is indented again

        # STAGE 2: REPORT the results from the newly built list
        # =============================================================

        # 6. Now that the first loop is finished, print a title
        print("\n--- Weekly Cognitive Coaching Plan ---")

        # This is the assessment message you wanted
        print(f"This is my assessment: your thoughts could be improved. Let me give you some tips.")

        # These are the detailed report lines
        print(f"Player: {player['name']}")
        print(f"You are having these thoughts: {player['thought']}")
        print(f"Coaching Point: Lets discuss how to frame this from a challenge to an opportunity")
        print("---")













