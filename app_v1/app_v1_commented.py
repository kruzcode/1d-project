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
DEFAULTS = {
    "theme_filter": [],
    "queue_slide": 120,
    "height_enable": False,
    "height_range": (0, 250),
    "toggle": False,
}

# Loop over every setting name in DEFAULTS
for key in DEFAULTS:
    # Only if this setting hasn't been saved in session state yet (e.g. on the first page load)...
    if key not in st.session_state:
        # ...store its default value so it persists across reruns
        st.session_state[key] = DEFAULTS[key]

# Show a "⚙️ Filters" button on the page; if it is clicked
if st.button("⚙️ Filters", key="open_filters"):
    # open the filter pop-up dialog as seen in line 29 in functions.py file
    filter_dialog()
 
# Make a list copy of all the themes the user selected in the filter dialog which we obtain previously
options = list( st.session_state.theme_filter )  

# Convert the queue slider value into the list of acceptable queue categories using the pre-defined function 'queue_cat()'
queue_time = queue_cat(st.session_state.queue_slide)

# If the user has not selected any themes
if options == []:
    # Treat it as "all themes" selected
    options=all_themes
    # Set the heading for the list below to "Our Attractions"
    table_2_header = 'Our Attractions'
    # Set top_recs as empty if options chosen is none
    top_recs = []
else:
    # Find the top recommendations that match the selected themes, queue categories and height
    # If the "Sort by queue time" toggle is on, group top recommendations by queue time
    if st.session_state.toggle:
        top_recs = find_recommendations_queue(ATTRACTIONS, options, queue_time)
    else:
        top_recs = find_recommendations_theme(ATTRACTIONS, options, queue_time)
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
    table_2_header = 'You might also like...'
 

# If the "Sort by queue time" toggle is on
if st.session_state.toggle:
    # Build the second list sorted/grouped by QUEUE TIME
    second_recs = filter_recommendations_queue(ATTRACTIONS, options, queue_time, top_recs)
else:
    # Build the second list sorted/grouped by THEME
    second_recs = filter_recommendations_theme(ATTRACTIONS, options, queue_time, top_recs)

# attration is the for loop index in the second table

# Check if seecond table is empty, if so, hide table
# Display the heading text chosen above ("Our Attractions" or "You might also like...")
if second_recs != []:
    st.write(table_2_header)
    
    for attraction in second_recs:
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
