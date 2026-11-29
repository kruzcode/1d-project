
Cohort Class: SC07 Team 7-12
Kruz Chan Jun Hao - 1011946
Reynard Yee Jing Hao - 1011897
Pandya Aydin Jusuf Abinaya - 1011272

OUR TICKETING WEB APP SYSTEM:
A built in attraction recommendation system that recommends users attractions to visit based on the various requirements and preferences that they input.

GENERAL LOGIC FLOW OF OUR CODE BELOW:
1. Data from User Input gets Stored:
    Each attraction is stored as a dictionary with:
        - Attraction name
        - Theme(s)
        - Queue length
        - Height recommendation
        - Attraction description

2. Data Stored gets Read:
    Capture the visitor’s selected theme, queue preference, and height.
    Using ‘st.sessionstate’ to read the user inputs as independent ‘sessions’ relative to the main interface.

3. Data Stored Used as Filter Criteria:
    Using a ‘for-loop’ AND ‘if-else’ functions to loop through attractions, and keep those that match the selected criteria.

4. Data Filtered get Ranked:
    Show the best matches first as "Your Top Recommendations", followed by a separate table for "You might also like"
    Togglable button allows for a choice to rank based on queue time, from short to medium to long.
