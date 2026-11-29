import numpy as np
import pandas as pd

# from app import athlete_df


def medal_tally_unused(df):
    """
    Calculates the overall medal tally by region.
    Note: This function is not currently used in app.py, as fetch_medal_tally is more flexible.
    """
    medal_tally_df = df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'])
    medal_tally_df = medal_tally_df.groupby('region').sum(numeric_only=True)[['Gold', 'Silver', 'Bronze']].sort_values(
        'Gold',
        ascending=False).reset_index()
    medal_tally_df['total'] = medal_tally_df['Gold'] + medal_tally_df['Silver'] + medal_tally_df['Bronze']

    # Convert to int
    for col in ['Gold', 'Silver', 'Bronze', 'total']:
        medal_tally_df[col] = medal_tally_df[col].astype('int')

    return medal_tally_df


def country_year_list(df):
    """
    Generates unique sorted lists of years and countries (regions) for selection.
    Includes 'Overall' option.
    """
    years = df['Year'].unique().tolist()
    years.sort()
    years.insert(0, 'Overall')

    country = sorted(df['region'].unique().tolist())  # 'Unknown' region will also be included
    country.insert(0, 'Overall')

    return years, country


def data_over_time(df, col):
    """
    Counts the number of unique occurrences of a specified column 'col' over each 'Year'.

    Args:
        df (pd.DataFrame): The input DataFrame.
        col (str): The name of the column to count unique values for (e.g., 'region', 'Event', 'Name').

    Returns:
        pd.DataFrame: A DataFrame with 'Year' and the count of unique 'col' values,
                      renamed to 'Count_of_{col}'.
    """
    # Drop duplicates based on 'Year' and the specified column to count unique instances per year
    # This ensures we count each unique region/event/athlete once per year in the context of yearly participation
    temp_df = df.drop_duplicates(['Year', col])

    # Group by 'Year' and count the number of unique items in 'col' for each year
    data_count_over_time = temp_df.groupby('Year').size().reset_index(name=f'Count_of_{col}')

    return data_count_over_time


def fetch_medal_tally(df, year, country):
    """
    Fetches medal tally based on selected year and country.
    """
    # Filter for rows that actually won a medal ('Gold', 'Silver', or 'Bronze')
    # Preprocessor ensures 'Medal' column is filled with 'No Medal' or actual medal values
    medal_df = df[df['Medal'].isin(['Gold', 'Silver', 'Bronze'])].copy()

    # Drop duplicates based on Team, NOC, Games, Year, City, Sport, Event to count unique medals
    # An athlete might be part of a team, but the medal is for the team/event.
    medal_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'], inplace=True)

    if year == 'Overall' and country == 'Overall':
        temp_df = medal_df
        group_by_col = 'region'
    elif year == 'Overall' and country != 'Overall':
        temp_df = medal_df[medal_df['region'] == country]
        group_by_col = 'Year'
    elif year != 'Overall' and country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(year)]
        group_by_col = 'region'
    elif year != 'Overall' and country != 'Overall':
        temp_df = medal_df[(medal_df['Year'] == int(year)) & (medal_df['region'] == country)]
        group_by_col = 'region'  # If both are selected, group by region (which will be the selected country)

    x = temp_df.groupby(group_by_col).sum(numeric_only=True)[['Gold', 'Silver', 'Bronze']].reset_index()

    if group_by_col == 'region':
        x.sort_values('Gold', ascending=False, inplace=True)
    else:  # group_by_col == 'Year'
        x.sort_values('Year', ascending=True, inplace=True)

    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']

    # Convert to int
    for col in ['Gold', 'Silver', 'Bronze', 'total']:
        x[col] = x[col].astype('int')

    return x


def most_successful(df, sport):
    """
    Finds the top 15 most successful athletes based on medal count for a given sport or overall.
    """

    # 1. Filter for rows where athletes actually won a medal
    # Preprocessor ensures 'Medal' column is filled with 'No Medal' or actual medal values
    temp_df = df[df['Medal'].isin(['Gold', 'Silver', 'Bronze'])].copy()

    # 2. Filter by sport if not 'Overall'
    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport'] == sport]

    # 3. Count medals for each athlete and get the top 15
    # Value counts gives us athlete names and their medal counts.
    # reset_index(name='Medals') converts it into a DataFrame with 'Name' and 'Medals' columns.
    top_15_df = temp_df['Name'].value_counts().reset_index(name='Medals').head(15)

    # 4. Merge to get 'Sport' and 'region' details for these top athletes
    # We merge on the 'Name' column.
    merged_df = top_15_df.merge(df, on='Name', how='left')

    # 5. Select relevant columns and remove potential duplicates based on athlete 'Name'
    # An athlete might appear multiple times in the merged_df due to multiple entries in the original df,
    # but we only need their name, total medals, one sport they participated in, and their region.
    x = merged_df[['Name', 'Medals', 'Sport', 'region']].drop_duplicates('Name')

    return x


def yearwise_medal_tally(df, country):
    """
    Calculates the year-wise medal tally for a specific country.
    """
    # Filter for rows where athletes actually won a medal
    temp_df = df[df['Medal'].isin(['Gold', 'Silver', 'Bronze'])].copy()

    # Drop duplicates to count unique medals (team events get one medal)
    temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'], inplace=True)

    # Filter for the selected country
    new_df = temp_df[temp_df['region'] == country]

    # Group by year and count the number of medals
    final_df = new_df.groupby('Year').count()['Medal'].reset_index()

    return final_df
def country_event_heatmap (df,country):
    temp_df = df[df['Medal'].isin(['Gold', 'Silver', 'Bronze'])].copy()

    temp_df.drop_duplicates(subset=['Team', 'NOC', 'Games', 'Year', 'City', 'Sport', 'Event', 'Medal'], inplace=True)

    new_df = temp_df[temp_df['region'] == country]
    pt = new_df.pivot_table(index='Sport', columns='Year', values='Medal', aggfunc='count').fillna(0)
    return pt
def most_successful_countrywise(df, country):
        temp_df = df[df['Medal'].isin(['Gold', 'Silver', 'Bronze'])].copy()

        if country != 'Overall':
            temp_df = temp_df[temp_df['region'] == country]

        top_10_df = temp_df['Name'].value_counts().reset_index(name='Medals').head(10)

        merged_df = top_10_df.merge(df, on='Name', how='left')

        x = merged_df[['Name', 'Medals', 'Sport']].drop_duplicates('Name')

        return x

def weight_vs_height(df, sport):
        athlete_d = df.drop_duplicates(subset=['Name', 'region'])

        # This line is redundant because your preprocessor.py already does this
        # athlete_d['Medal'].fillna('No Medal', inplace=True)

        # --- START FIX ---
        # Handle the 'Overall' case
        if sport == 'Overall':
            # If 'Overall', return the entire unfiltered athlete DataFrame
            return athlete_d
        else:
            # If a specific sport is selected, filter for that sport
            temp_d = athlete_d[athlete_d['Sport'] == sport]
            return temp_d
        # --- END FIX ---
def men_vs_women(df):
    athlete_df = df.drop_duplicates(subset=['Name', 'region'])

    men = athlete_df[athlete_df['Sex'] == 'M'].groupby('Year').count()['Name'].reset_index()
    women = athlete_df[athlete_df['Sex']=='F'].groupby('Year').count()['Name'].reset_index()

    final_df = men.merge(women, on='Year', how='left')
    final_df.rename(columns={'Name_x':'Male','Name_y':'Female'}, inplace=True)
    final_df.fillna(0, inplace=True)
    return final_df