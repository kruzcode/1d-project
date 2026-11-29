'''
Cohort Class: SC07 Team 7-12
Kruz Chan Jun Hao - 1011946
Reynard Yee Jing Hao - 1011897
Pandya Aydin Jusuf Abinaya - 1011272
'''

import streamlit as st
from attractions_dict import all_themes, ATTRACTIONS
from functions import *


st.title("Welcome to Panda Theme Park! Please enjoy our attractions!")
st.image("po.jpg")

# Dictionary of the default value for each setting stored in session state
DEFAULT_SETTINGS = {
    "saved_theme_selection": [],
    "saved_queue_range": 120,
    "saved_height_toggle_state": False,
    "saved_height_range": (0, 250),
    "saved_sort_toggle_state": False,
}

# Loop over every setting name in DEFAULT_SETTINGS
for setting_name in DEFAULT_SETTINGS:
    # Only if this setting hasn't been saved in session state yet (e.g. on the first page load)...
    if setting_name not in st.session_state:
        # ...store its default value so it persists across reruns
        st.session_state[setting_name] = DEFAULT_SETTINGS[setting_name]

# Show a "⚙️ Filters" button on the page; if it is clicked
if st.button("⚙️ Filters", key="open_filters"):
    # open the filter pop-up dialog defined in functions.py (show_filter_dialog)
    show_filter_dialog()

# Make a list copy of all the themes the user selected in the filter dialog which we obtain previously
chosen_themes = list(st.session_state.saved_theme_selection)

# Convert the queue slider value into the list of acceptable queue categories using the pre-defined function
allowed_queues = get_allowed_queue_categories(st.session_state.saved_queue_range)

# If the user has not selected any themes
if chosen_themes == []:
    # Treat it as "all themes" selected
    chosen_themes = all_themes
    # Set the heading for the list below to "Our Attractions"
    second_list_heading = 'Our Attractions'
    # Set top_recs as empty if no themes were chosen
    top_recs = []
else:
    # Find the top recommendations that match the selected themes, queue categories and height
    # If the "Sort by queue time" toggle is on, group top recommendations by queue time
    if st.session_state.saved_sort_toggle_state:
        top_recs = find_top_recs_by_queue(ATTRACTIONS, chosen_themes, allowed_queues)
    else:
        top_recs = find_top_recs_by_theme(ATTRACTIONS, chosen_themes, allowed_queues)
    # If any top recommendations were found
    if top_recs:
        st.write("Your Top Recommendations")
        # attraction becomes the for loop index
        for attraction in top_recs:
            # Create a nice visual panel/box/card for this attraction
            with st.container(border=True):
                # Show the attraction's name as a SUBheading
                st.subheader(attraction["name"])
                # Show the attraction's description
                st.write(attraction["description"])

                # Create three side-by-side columns for the details
                col1, col2, col3 = st.columns(3)
                # In column 1
                with col1:
                    # Show the theme(s) as small caption text
                    st.caption(f"🎯 **Theme:** {attraction['theme']}")
                # In column 2
                with col2:
                    # Show the queue category as small caption text
                    st.caption(f"⏱️ **Queue:** {attraction['queue_time']}")
                # In column 3
                with col3:
                    # Show the height restriction as small caption text
                    st.caption(f"📏 **Height:** {attraction['height_restriction']}")

    # Set the heading for the list below to "You might also like..."
    # NOTE that this is still WITHIN the else statement block
    second_list_heading = 'You might also like...'


# If the "Sort by queue time" toggle is on
if st.session_state.saved_sort_toggle_state:
    # Build the second list sorted/grouped by QUEUE TIME
    other_recs = find_other_recs_by_queue(ATTRACTIONS, chosen_themes, allowed_queues, top_recs)
else:
    # Build the second list sorted/grouped by THEME
    other_recs = find_other_recs_by_theme(ATTRACTIONS, chosen_themes, allowed_queues, top_recs)

# Check if the second list is empty; if so, hide it
# Otherwise display the heading text chosen above ("Our Attractions" or "You might also like...")
if other_recs != []:
    st.write(second_list_heading)

    # attraction is the for loop index in the second list
    for attraction in other_recs:
        # Create a bordered box/card for this attraction
        with st.container(border=True):
            # Show the attraction's name as a SUBheading
            st.subheader(attraction["name"])
            # Show the attraction's description
            st.write(attraction["description"])

            # Create three side-by-side columns for the details
            col1, col2, col3 = st.columns(3)
            # In column 1
            with col1:
                # Show the theme(s) as small caption text
                st.caption(f"🎯 **Theme:** {attraction['theme']}")
            # In column 2
            with col2:
                # Show the queue category as small caption text
                st.caption(f"⏱️ **Queue:** {attraction['queue_time']}")
            # In column 3
            with col3:
                # Show the height restriction as small caption text
                st.caption(f"📏 **Height:** {attraction['height_restriction']}")
