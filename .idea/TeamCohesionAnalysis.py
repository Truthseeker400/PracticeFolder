# The Scenario: Team Cohesion Analysis 🤝
# You're a sport psychologist analyzing post-match survey data to get a
# snapshot of the team's overall cohesion and morale.
# Your task is to categorize each player's response and count how many players
# fall into "High," "Medium," and "Low" cohesion categories.

# start with a list of dictionaries called survey_responses.
# Each dictionary will contain:

# Initialize Counters: Before your loop, create three counter variables and
# set them all to zero:

high_cohesion_count = 0

medium_cohesion_count = 0

low_cohesion_count = 0

survey_responses = [

    {

        "player_id": "PO01",
        "position": "Defender",
        "team_communication":  1,
        "trust_in_teammates":  1

    },
    {
        "player_id" : "PO02",
        "position" : "Midfield",
        "team_communication" : 4,
        "trust_in_teammates" : 5

    },
    {
        "player_id" : "PO03",
        "position" : "Striker",
        "team_communication" : 5,
        "trust_in_teammates" : 5

    },
    {

        "player_id": "PO04",
        "position": "Defender",
        "team_communication":  5,
        "trust_in_teammates":  5
    },
    {

        "player_id" : "PO05",
        "position" : "Midfield",
        "team_communication" : 2,
        "trust_in_teammates" : 2
    },
    {

        "player_id" : "PO06",
        "position" : "Striker",
        "team_communication" :3,
        "trust_in_teammates" : 3
    },



]

# Write the Loop and Logic: Write a for loop that iterates through your
# survey_responses list.

for player in survey_responses:

        # 3. inside the loop, use an if/elif/else statement. In the list
        # categorize each player: High Cohesion: If team_communication is
        # 4 or higher and trust_in_teammates is 4 or higher, add 1 to high_cohesion_count.
        # Low Cohesion: If team_communication is 2 or lower or trust_in_
        # teammates is 2 or lower, add 1 to low_cohesion_count.
        # Medium Cohesion: Any other combination falls into this category.
        # Add 1 to medium_cohesion_count.

        if player ["team_communication"] >= 4 and player ["trust_in_teammates"] >= 4:
            high_cohesion_count = high_cohesion_count + 1

        elif player ["team_communication"] <= 2 and player ["trust_in_teammates"] <= 2:
            low_cohesion_count = low_cohesion_count + 1

        else:
            medium_cohesion_count = medium_cohesion_count + 1

            # STAGE 2: REPORT the results from the newly built list

            print("\n--- Group cohesion report for DMP ---")

            print(f"Hello coach.These are the cohesion scores for the squad")











