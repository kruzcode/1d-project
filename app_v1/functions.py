'''
Cohort Class: SC07 Team 7-12
Kruz Chan Jun Hao - 1011946
Reynard Yee Jing Hao - 1011897
Pandya Aydin Jusuf Abinaya - 1011272
'''

import streamlit as st
from attractions_dict import *
# Define a function that resets all filters back to their defaults (used by the "Clear Selections" button)
def init_dialogue():      
    # Reset all saved to empty
    # Reset the saved theme selection to empty
    st.session_state.theme_filter = []
    st.session_state.queue_slide = 120
    st.session_state.height_range = (0,250)
    st.session_state.toggle = False
   ''' st.session_state.height_enable = False'''

    # Reset all current to empty
    st.session_state.height_range_entry = (0, 250)
    st.session_state.theme_selection_entry = [] 
    st.session_state.queue_range_entry = 120
    st.session_state.height_toggle_entry = False
    st.session_state.toggle_state_entry = False

# Decorator: turns the function below into a pop-up dialog titled "Filters" that can't be dismissed by clicking outside it
@st.dialog("Filters", dismissible=False)  
 # Define the function that builds the contents of the filter pop-up
def filter_dialog():
    # Show multi-select pill buttons for themes and save the chosen themes to session state
    st.session_state.theme_filter = st.pills(
        # The label of the pills widget (hidden below)
        "Themes",
        options=all_themes, 
        # Allow selecting more than one pill at once
        selection_mode="multi",
        # Pre-select whatever themes were previously chosen
        default=st.session_state.theme_filter,
        # Hide the label text so only the pills are visible
        label_visibility="collapsed",
        # Unique key called 'd_theme' that identifies this widget in session state
        key='theme_selection_entry')
    # Show a slider for queue preference, which starts at the saved value, and saves the result to session state
    st.session_state.queue_slide = st.slider("Your Queue Preference (min)", min_value=0, max_value=120, value=st.session_state.queue_slide, key='queue_range_entry')
 
    # Show a toggle switch to enable the height filter and save its on/off state to session state; outputs as a boolean (T/F)
    st.session_state.height_enable = st.toggle("Enable Height Restriction", value=st.session_state.height_enable, key='height_toggle_entry')
 
    # Only if the height toggle is on
    if st.session_state.height_enable == True:
        # Show a range slider (0-250 cm) for the group's heights and save the chosen range to session state
        st.session_state.height_range = st.slider("Your Group's Height Range (cm)", min_value=0, max_value=250, value=st.session_state.height_range, key='height_range_entry')
    else:
       pass
     
    # Show a toggle for sorting results by queue time and save its on/off state to session state; outputs as boolean (T/F)
    st.session_state.toggle = st.toggle("Sort by queue time", value=st.session_state.toggle, key='toggle_state_entry')
      
    # Create two side-by-side columns for the two buttons
    c1, c2 = st.columns(2)
    with c1:
        # Add a "Clear Selections" button that resets all filters when clicked
        clear_button = st.button("Clear Selections", type="primary", width="stretch", on_click=init_dialogue)    

    with c2:
        # Add a full-width primary "Save & Close" button
        close_button = st.button("Save & Close", type="primary", width="stretch")
     
    # If  "Save & Close" button was clicked
    if close_button:
        # re-run the app and apply the saved filters
        st.rerun()

# Define a function that filters by height requirement
def check_height(attraction):
    # If the height restriction filter is toggled on
    if st.session_state.height_enable == True:
        # check if height range fits the attraction's allowed range; outputs boolean
        # 'attraction_height' is later defined in line 220
        # 'height_restriction() is defined later on in line 231
        check_height = height_restriction(st.session_state.height_range, attraction_height(attraction))
    else:
        # every attraction passes, so the result is True
        check_height = True
    # do this rather than just return True' because check_height will be used in steps further down, so helps with labelling
    return check_height

# Define a function that converts an attraction's height text (e.g. "102-250 cm") into a (low, high) pair of numbers - as a text
def attraction_height(r):
    # Take the height text, removes "cm", and trim spaces
    # Consider changing the variable named "str" as it shadows Python's built-in str function (?)
    str = r["height_restriction"].replace("cm", "").strip()
    low, high = str.split("-")
    # Return both values converted to whole numbers, now as a tuple
    return (int(low), int(high))

# Define a function that checks whether the group's height range fits inside the attraction's allowed range
# height_res is height restriction & height_ran is height range
def height_restriction(height_ran, height_res):
    # Unpack the ATTRACTION'S ALLOWED RANGE into its minimum (x1) and maximum (x2)
    x1, x2 = height_res
    # Unpack the USER'S CHOSEN RANGE into its minimum (y1) and maximum (y2)
    y1, y2 = height_ran
    if (x1 <= y1) and (x2 >= y2):
        return True
    else:
        return False

    
# Define a function that turns a queue time in minutes into a list of acceptable queue categories
def queue_cat(t):
    # initialise (define) cat as an empty list
    cat = []
    if t >= 0:
        cat.append('short')
    if t > 40:
        cat.append('medium')
    if t > 80:
        cat.append('long')
    return cat

 # Define a function that finds extra recommendations, ordered with QUEUE TIME as the outermost loop
# Used when sorting by queue time
def filter_recommendations_queue(attractions_list, theme_choice, queue_choice, top_rec):
    # Initialise out as an empty list in this function
    out = []
    # Loop over each acceptable queue category
    # Outermost loop, so results are grouped by QUEUE TIME
    # time is set as the for loop index
    for time in queue_choice:                      
        # theme is set as the for loop index
        for theme in theme_choice:                
            # attraction is set as the for loop index
            for attraction in attractions_list:    
                # If:
                # - theme matches,
                # - height passes,
                # - queue category matches, and
                # - attraction isn't already in the results/top_recs
                if (theme in attraction["theme"]) and check_height(attraction) and (time in attraction['queue_time']) and (attraction not in out) and (attraction not in top_rec):
                    # Add the attraction to the results
                    out.append(attraction)       
    return out

# Define a function that finds extra recommendations, ordered with THEME as the outermost loop
# Used when NOT sorting by queue time
def filter_recommendations_theme(attractions_list, theme_choice, queue_choice, top_rec):
    # Initialise out as an empty list in this function
    out = []
    # Loop over each chosen theme
    # Outermost loop, so results are grouped by THEME
    for theme in theme_choice:                      
        # time set as the for loop index
        for time in queue_choice:                
            # attraction set as the for loop index
            for attraction in attractions_list:    
                # If:
                # - theme matches,
                # - height passes,
                # - queue category matches, and
                # - attraction isn't already in the results/top_recs
                if (theme in attraction["theme"]) and check_height(attraction) and (time in attraction['queue_time']) and (attraction not in out) and (attraction not in top_rec):
                    # ...add the attraction to the results
                    out.append(attraction)       
    return out
    
# Top recommendations, grouped by QUEUE TIME (short, then medium, then long)
def find_recommendations_queue(attractions_list, theme_choice, queue_choice):
    out = []
    # Outermost loop is queue time, so results are grouped by queue category
    for time in queue_choice:
        for attraction in attractions_list:
            attraction_themes = attraction["theme"].split(", ")
            has_all_themes = True
            for theme in theme_choice:
                if theme not in attraction_themes:
                    has_all_themes = False
            if has_all_themes and (time in attraction['queue_time']) and check_height(attraction):
                out.append(attraction)
    return out

def find_recommendations_theme(attractions_list, theme_choice, queue_choice):
    exact_matches = []
    extra_theme_matches = []
    for attraction in attractions_list:
        attraction_themes = attraction["theme"].split(", ")
        has_all_themes = True
        for theme in theme_choice:
            if theme not in attraction_themes:
                has_all_themes = False
        # queue_choice is a list like ['short', 'medium']
        if has_all_themes and (attraction['queue_time'] in queue_choice) and check_height(attraction):
            # Same number of themes as chosen means it has no extra themes
            if len(attraction_themes) == len(theme_choice):
                exact_matches.append(attraction)
            else:
                extra_theme_matches.append(attraction)
    # Join the two lists: exact matches first, then the ones with extra themes
    return exact_matches + extra_theme_matches
