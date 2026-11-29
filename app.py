# FILE: app.py
import streamlit as st
import pandas as pd
import preprocessor
import helper
import plotly.express as px
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.figure_factory as ff

# --- Load and Preprocess Data ---
# 1. Load the raw data in the main app file
try:
    df = pd.read_csv('athlete_events.csv')
    region_df = pd.read_csv('noc_regions.csv')
except FileNotFoundError as e:
    st.error(f"Error loading data files: {e}")
    st.error("Please make sure 'athlete_events.csv' and 'noc_regions.csv' are in the same folder as app.py")
    st.stop()  # Stop the app if files are missing

# 2. Call the preprocess function WITH the required arguments
df = preprocessor.preprocess(df, region_df)

# --- Streamlit Sidebar ---
st.sidebar.title('Olympics Analysis')
st.sidebar.markdown("🏅 **Olympic Games**")
user_menu = st.sidebar.radio(
    'Select an Option',
    ('Medal Tally', 'Overall Analysis', 'Country-Wise Analysis', 'Athlete-wise Analysis')
)

# --- Medal Tally Section ---
if user_menu == 'Medal Tally':
    st.sidebar.header('Medal Tally')
    years, country = helper.country_year_list(df)
    selected_year = st.sidebar.selectbox('Select Year', years)
    selected_country = st.sidebar.selectbox('Select Country', country)

    medal_tally_df = helper.fetch_medal_tally(df, selected_year, selected_country)
    # Added a title to the main page for clarity
    if selected_year == 'Overall' and selected_country == 'Overall':
        st.header('Overall Medal Tally')
    elif selected_year != 'Overall' and selected_country == 'Overall':
        st.header(f'Medal Tally for {selected_year} Olympics')
    elif selected_year == 'Overall' and selected_country != 'Overall':
        st.header(f'Overall Medal Tally for {selected_country}')
    else:
        st.header(f'{selected_country} Medal Tally in {selected_year}')

    st.table(medal_tally_df) # Use the renamed variable

# --- Overall Analysis Section ---
if user_menu == 'Overall Analysis':
    st.title('Overall Analysis - Top Statistics')

    editions = df['Year'].unique().shape[0] - 1 # Subtract 1 because 1896 is the first valid year, not 0-indexed
    cities = df['City'].unique().shape[0]
    sports = df['Sport'].unique().shape[0]
    events = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations = df['region'].unique().shape[0]

    col1, col2, col3 = st.columns(3)
    with col1:
        st.header('Editions')
        st.title(editions)
    with col2:
        st.header('Hosts')
        st.title(cities)
    with col3:
        st.header('Sports')
        st.title(sports)

    col4, col5, col6 = st.columns(3) # Use new column variables to avoid confusion
    with col4:
        st.header('Events')
        st.title(events)
    with col5:
        st.header('Nations')
        st.title(nations)
    with col6:
        st.header('Athletes')
        st.title(athletes)

    # --- Participating Nations Over Time ---
    nations_over_time_df = helper.data_over_time(df, 'region')
    fig_nations = px.line(nations_over_time_df, x='Year', y='Count_of_region',
                          labels={'Year': 'Edition', 'Count_of_region': 'Number of Participating Nations'})
    st.title('Participating Nations Over The Years')
    st.plotly_chart(fig_nations)

    # --- Events Over Time ---
    events_over_time_df = helper.data_over_time(df, 'Event')
    fig_events = px.line(events_over_time_df, x='Year', y='Count_of_Event',
                         labels={'Year': 'Edition', 'Count_of_Event': 'Number of Events'})
    st.title('Events Over The Years')
    st.plotly_chart(fig_events)

     # --- athletes Over Time ---
    athletes_over_time_df = helper.data_over_time(df, 'Name')
    fig_athletes = px.line(athletes_over_time_df, x='Year', y='Count_of_Name',
                         labels={'Year': 'Edition', 'Count_of_Name': 'Name'})
    st.title('athletes Over The Years')
    st.plotly_chart(fig_athletes)

    st.title('No. of Events Over The Years(Every Sports)')
    fig,ax = plt.subplots(figsize=(20,20))
    x = df.drop_duplicates (['Year', 'Sport','Event'])
    ax = sns.heatmap(x.pivot_table(index='Sport', columns='Year', values='Event',aggfunc='count').fillna(0).astype('int'), annot=True)
    st.pyplot(fig)

    st.title('Most Successful Athletes')
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,'Overall')

    selected_sport = st.selectbox('Select Sport', sport_list)
    successful_athlete_df = helper.most_successful(df, selected_sport)
    st.table(successful_athlete_df)




# --- Country-Wise Analysis Section (Placeholder) ---
if user_menu == 'Country-Wise Analysis':

    st.sidebar.title('Country Wise Analysis')
    country_list = sorted(
        df['region'].dropna().astype(str).unique().tolist()
    )

    selected_country = st.sidebar.selectbox('Select Country', country_list)
    country_df = helper.yearwise_medal_tally(df, selected_country)


    fig = px.line(country_df, x='Year', y='Medal')
    st.title(selected_country + ' Medal Tally over the Years')
    st.plotly_chart(fig)
    st.title(selected_country + ' excels in the following sports')

    pt = helper.country_event_heatmap(df, selected_country)

    if pt.empty:
        st.info(
            f"No Olympic medal records found for {selected_country}. "
            "Therefore, a medal-based sports heatmap is not available."
        )
    else:
        fig, ax = plt.subplots(figsize=(20, 20))
        sns.heatmap(pt, annot=True, ax=ax, cmap="YlOrRd")
        st.pyplot(fig)
        plt.close(fig)

    st.title('Most successful Athletes of ' + selected_country)

    top_10_df = helper.most_successful_countrywise(df, selected_country)

    if top_10_df.empty:
        st.info(f"No medal-winning athletes found for {selected_country}.")
    else:
        st.table(top_10_df)

# --- Athlete-Wise Analysis Section ---
if user_menu == 'Athlete-wise Analysis':
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    # --- Plot 1: Distribution of Age (Overall, Gold, Silver, Bronze) ---
    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal'] == 'Gold']['Age'].dropna()
    x3 = athlete_df[athlete_df['Medal'] == 'Silver']['Age'].dropna()
    x4 = athlete_df[athlete_df['Medal'] == 'Bronze']['Age'].dropna()

    # Filter out any empty lists from the data passed to create_distplot
    # This prevents ValueError if a medal category has no age data
    plot_data_age = [series for series in [x1, x2, x3, x4] if not series.empty]
    plot_labels_age = [label for series, label in zip([x1, x2, x3, x4], ['Overall Age', 'Gold Medalist', 'Silver Medalist', 'Bronze Medalist']) if not series.empty]


    if plot_data_age: # Only attempt to plot if there's actual data
        fig_age = ff.create_distplot(
            plot_data_age,
            plot_labels_age,
            show_hist=False,
            show_rug=False
        )
        fig_age.update_layout(autosize=False, width=1000, height=600)
        st.title('Distribution of Age (Overall & Medalists)')
        st.plotly_chart(fig_age)
    else:
        st.warning("No valid age data found for overall or medalists to plot age distribution.")


    # --- Plot 2: Distribution of Age wrt Sports ---
    x_sports_data = [] # Renamed for clarity
    name_sports_labels = [] # Renamed for clarity

    famous_sports = [
        'Basketball', 'Judo', 'Football', 'Tug-of-War', 'Athletics',
        'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
        'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
        'Water Polo', 'Hockey', 'Rowing', 'Fencing',
        'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving', 'Canoeing',
        'Tennis', 'Golf', 'Softball', 'Archery',
        'Volleyball', 'Synchronized Swimming', 'Table Tennis', 'Baseball',
        'Rhythmic Gymnastics', 'Rugby Sevens', 'Ice Hockey',
        'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo'
    ]

    for sport in famous_sports:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        gold_age_data = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()

        # ONLY append if the series is NOT empty
        if not gold_age_data.empty:
            x_sports_data.append(gold_age_data)
            name_sports_labels.append(sport)

    if x_sports_data: # Only attempt to plot if there's actual data for at least one sport
        fig_sports = ff.create_distplot(x_sports_data, name_sports_labels, show_hist=False, show_rug=False)
        fig_sports.update_layout(autosize=False, width=1000, height=600)
        st.title('Distribution of Age wrt Gold Medalist Athletes in Famous Sports')
        st.plotly_chart(fig_sports)
    else:
        st.warning("No valid gold medalist age data found for famous sports to plot age distribution.")
    st.title('Weight vs Height')
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,'Overall')

    selected_sport = st.selectbox('Select Sport', sport_list)

    temp_dfi = helper.weight_vs_height(df,selected_sport)
    fig , ax = plt.subplots()
    ax  = sns.scatterplot(data=temp_dfi, x='Weight', y='Height', hue='Medal', style='Sex', s=60)

    st.pyplot(fig)

    st.title('Men Vs Women Participation Over the Years')
    final = helper.men_vs_women(df)
    fig = px.line(final, x='Year', y=['Male','Female'] )
    st.plotly_chart(fig)