'''
Cohort Class: SC07 Team 7-12
Kruz Chan Jun Hao - 1011946
Reynard Yee Jing Hao - 1011897
Pandya Aydin Jusuf Abinaya - 1011272
'''

import streamlit as st
from attractions_dict import all_themes

# Define a function that resets all filters back to their defaults (used by the "Clear Selections" button)
def reset_filters():
    # Reset the saved settings (the ones the rest of the app reads)
    st.session_state.saved_theme_selection = []
    st.session_state.saved_queue_range = 120
    st.session_state.saved_height_range = (0, 250)
    st.session_state.saved_height_toggle_state = False
    st.session_state.saved_sort_toggle_state = False

    # Reset the widgets inside the dialog so they also display the defaults
    st.session_state.theme_selection_entry = []
    st.session_state.queue_range_entry = 120
    st.session_state.height_toggle_entry = False
    st.session_state.height_range_entry = (0, 250)
    st.session_state.sort_toggle_entry = False

# Decorator: turns the function below into a pop-up dialog titled "Filters" that can't be dismissed by clicking outside it
@st.dialog("Filters", dismissible=False)
# Define the function that builds the contents of the filter pop-up
def show_filter_dialog():
    # Show multi-select pill buttons for themes and save the chosen themes to session state
    st.session_state.saved_theme_selection = st.pills(
        # The label of the pills widget (hidden below)
        "Themes",
        options=all_themes,
        # Allow selecting more than one pill at once
        selection_mode="multi",
        # Pre-select whatever themes were previously chosen
        default=st.session_state.saved_theme_selection,
        # Hide the label text so only the pills are visible
        label_visibility="collapsed",
        # Unique key 'theme_selection_entry' that identifies this widget in session state
        key='theme_selection_entry')
    # Show a slider for queue preference, which starts at the saved value, and saves the result to session state
    st.session_state.saved_queue_range = st.slider("Your Queue Preference (min)", min_value=0, max_value=120, value=st.session_state.saved_queue_range, key='queue_range_entry')

    # Show a toggle switch to enable the height filter and save its on/off state to session state; outputs as a boolean (T/F)
    st.session_state.saved_height_toggle_state = st.toggle("Enable Height Restriction", value=st.session_state.saved_height_toggle_state, key='height_toggle_entry')

    # Only if the height toggle is on
    if st.session_state.saved_height_toggle_state == True:
        # Show a range slider (0-250 cm) for the group's heights and save the chosen range to session state
        st.session_state.saved_height_range = st.slider("Your Group's Height Range (cm)", min_value=0, max_value=250, value=st.session_state.saved_height_range, key='height_range_entry')

    # Show a toggle for sorting results by queue time and save its on/off state to session state; outputs as boolean (T/F)
    st.session_state.saved_sort_toggle_state = st.toggle("Sort by queue time", value=st.session_state.saved_sort_toggle_state, key='sort_toggle_entry')

    # Create two side-by-side columns for the two buttons
    left_column, right_column = st.columns(2)
    with left_column:
        # Add a "Clear Selections" button that resets all filters when clicked
        st.button("Clear Selections", type="primary", width="stretch", on_click=reset_filters)

    with right_column:
        # Add a full-width primary "Save & Close" button
        close_button = st.button("Save & Close", type="primary", width="stretch", on_click = st.rerun)

    # If "Save & Close" button was clicked
  #  if close_button:
        # re-run the app and apply the saved filters
#        st.rerun()

# Define a function that checks whether an attraction passes the height filter
def passes_height_filter(attraction):
    # If the height restriction filter is toggled on
    if st.session_state.saved_height_toggle_state == True:
        # check if the group's height range fits the attraction's allowed range; outputs boolean
        # see get_attraction_height_range() and height_range_fits() below
        passes = height_range_fits(st.session_state.saved_height_range, get_attraction_height_range(attraction))
    else:
        # filter is off, so every attraction passes
        passes = True
    return passes

# Define a function that converts an attraction's height text (e.g. "102-250 cm") into a (low, high) pair of numbers
def get_attraction_height_range(attraction):
    # Take the height text, remove "cm", and trim spaces, e.g. "102-250"
    height_text = attraction["height_restriction"].replace("cm", "").strip()
    low, high = height_text.split("-")
    # Return both values converted to whole numbers, now as a tuple
    return (int(low), int(high))

# Define a function that checks whether the group's height range fits inside the attraction's allowed range
def height_range_fits(group_height_range, attraction_height_range):
    # Unpack the ATTRACTION'S ALLOWED RANGE into its minimum and maximum
    attraction_min, attraction_max = attraction_height_range
    # Unpack the GROUP'S CHOSEN RANGE into its minimum and maximum
    group_min, group_max = group_height_range
    if (attraction_min <= group_min) and (attraction_max >= group_max):
        return True
    else:
        return False

# Define a function that turns a queue time in minutes into a list of acceptable queue categories
def get_allowed_queue_categories(max_queue_minutes):
    # initialise allowed_queues as an empty list
    allowed_queues = []
    if max_queue_minutes >= 0:
        allowed_queues.append('short')
    if max_queue_minutes > 40:
        allowed_queues.append('medium')
    if max_queue_minutes > 80:
        allowed_queues.append('long')
    return allowed_queues

# Define a function that finds the "You might also like" list, ordered with QUEUE TIME as the outermost loop
# Used when sorting by queue time
def find_other_recs_by_queue(all_attractions, chosen_themes, allowed_queues, top_recs):
    # Initialise results as an empty list in this function
    results = []
    # Loop over each acceptable queue category
    # Outermost loop, so results are grouped by QUEUE TIME
    for queue_category in allowed_queues:
        for theme in chosen_themes:
            for attraction in all_attractions:
                # If:
                # - theme matches,
                # - height passes,
                # - queue category matches, and
                # - attraction isn't already in the results/top_recs
                if (theme in attraction["theme"]) and passes_height_filter(attraction) and (queue_category in attraction['queue_time']) and (attraction not in results) and (attraction not in top_recs):
                    # Add the attraction to the results
                    results.append(attraction)
    return results

# Define a function that finds the "You might also like" list, ordered with THEME as the outermost loop
# Used when NOT sorting by queue time
def find_other_recs_by_theme(all_attractions, chosen_themes, allowed_queues, top_recs):
    # Initialise results as an empty list in this function
    results = []
    # Loop over each chosen theme
    # Outermost loop, so results are grouped by THEME
    for theme in chosen_themes:
        for queue_category in allowed_queues:
            for attraction in all_attractions:
                # If:
                # - theme matches,
                # - height passes,
                # - queue category matches, and
                # - attraction isn't already in the results/top_recs
                if (theme in attraction["theme"]) and passes_height_filter(attraction) and (queue_category in attraction['queue_time']) and (attraction not in results) and (attraction not in top_recs):
                    # Add the attraction to the results
                    results.append(attraction)
    return results

# Top recommendations (attractions with ALL chosen themes), grouped by QUEUE TIME (short, then medium, then long)
# Used when sorting by queue time
def find_top_recs_by_queue(all_attractions, chosen_themes, allowed_queues):
    results = []
    # Outermost loop is queue time, so results are grouped by queue category
    for queue_category in allowed_queues:
        for attraction in all_attractions:
            # Split "relaxation, sightseeing, thrill" into a list of theme names
            attraction_themes = attraction["theme"].split(", ")
            # Assume the attraction has every chosen theme until we find one it is missing
            has_all_themes = True
            for theme in chosen_themes:
                if theme not in attraction_themes:
                    has_all_themes = False
            if has_all_themes and (queue_category in attraction['queue_time']) and passes_height_filter(attraction):
                results.append(attraction)
    return results

# Top recommendations (attractions with ALL chosen themes), ordered by THEME fit:
# attractions with ONLY the chosen themes come first, then those with extra themes
# Used when NOT sorting by queue time
def find_top_recs_by_theme(all_attractions, chosen_themes, allowed_queues):
    exact_matches = []
    extra_theme_matches = []
    for attraction in all_attractions:
        attraction_themes = attraction["theme"].split(", ")
        has_all_themes = True
        for theme in chosen_themes:
            if theme not in attraction_themes:
                has_all_themes = False
        # allowed_queues is a list like ['short', 'medium']
        if has_all_themes and (attraction['queue_time'] in allowed_queues) and passes_height_filter(attraction):
            # Same number of themes as chosen means it has no extra themes
            if len(attraction_themes) == len(chosen_themes):
                exact_matches.append(attraction)
            else:
                extra_theme_matches.append(attraction)
    # Join the two lists: exact matches first, then the ones with extra themes
    return exact_matches + extra_theme_matches
