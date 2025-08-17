import pandas as pd
import numpy as np


def match_gnd_gender(corr_df: pd.DataFrame, gnd_df: pd.DataFrame) -> pd.DataFrame:
    """
    Identify the gender of the correspondents by using the name and gender of the person registered in GND.
    Parameters:
        corr_df (pd.DataFrame): The DataFrame containing extracted letter data.
        gnd_df (pd.DataFrame): The DataFrame containing GND identifiers for persons mentioned in the letters.
    Returns:
        corr_df (pd.DataFrame): The updated DataFrame with gender codes.
    """
    for names in gnd_df.itertuples():
        name = getattr(names, 'preferredName')
        for sender_name in corr_df['sender']:
            if sender_name in name:
                gender = getattr(names, 'gender')
                corr_df.loc[corr_df['sender'] == sender_name, 'sender_gender'] = gender

        for receiver_name in corr_df['receiver']:
            if receiver_name in name:
                gender = getattr(names, 'gender')
                corr_df.loc[corr_df['receiver'] == receiver_name, 'receiver_gender'] = gender

    corr_df.loc[corr_df['sender_gender'] == 'no value', 'sender_gender'] = 'none'
    corr_df.loc[corr_df['receiver_gender'] == 'no value', 'receiver_gender'] = 'none'
    corr_df['sender_gender'].replace(np.nan, 'none', inplace = True)
    corr_df['receiver_gender'].replace(np.nan, 'none', inplace = True)
    print(corr_df[['sender_gender', 'receiver_gender']].head())
    return corr_df


def get_firstname(corr_df: pd.DataFrame) -> pd.DataFrame:
    """
    Get the first name for matching name and gender.
    Parameters:
        corr_df (pd.DataFrame): The DataFrame containing extracted letter data.
    Returns:
        corr_df (pd.DataFrame): The updated DataFrame contatining first name data.
    """
    sender_names = corr_df['sender'].str.split()
    sender_name = [names[0] for names in sender_names]
    corr_df['sender_first_name'] = sender_name
    receiver_names = corr_df['receiver'].str.split()
    receiver_name = [names[0] for names in receiver_names]
    corr_df['receiver_first_name'] = receiver_name
    print(corr_df[['sender_first_name', 'receiver_first_name']].head())
    return corr_df


def match_firstname_gender(corr_df: pd.DataFrame, name_df:pd.DataFrame) -> pd.DataFrame:
    """
    Identify the gender of the correspondents by using the first name and gender of the person registered in open data.
    Parameters:
        corr_df (pd.DataFrame): The DataFrame with gender codes already identified through GND.
        name_df (pd.DataFrame): The DataFrame containing name and gender data from open data of Köln.
    Returns:
        corr_df (pd.DataFrame): The updated DataFrame with gender codes.
    """
    none_sender_gender_df = corr_df[corr_df.sender_gender == 'none']
    sender_name_list = none_sender_gender_df['sender_first_name'].to_list()
    sender_gender_list = []
    for cnt, sender_name in enumerate(sender_name_list, start=1): 
        for names in name_df.itertuples():
            name = getattr(names, 'vorname')
            if sender_name == name:
                gender = getattr(names, 'geschlecht')
                sender_gender_list.append(gender)

        if len(sender_gender_list) < cnt:
            sender_gender_list.append('n')

    corr_df.loc[corr_df['sender_gender'] == 'none', 'sender_gender'] = sender_gender_list

    none_receiver_gender_df = corr_df[corr_df.receiver_gender == 'none']
    receiver_name_list = none_receiver_gender_df['receiver_first_name'].to_list()
    receiver_gender_list = []
    for cnt, receiver_name in enumerate(receiver_name_list, start=1): 
        for names in name_df.itertuples():
            name = getattr(names, 'vorname')
            if receiver_name == name:
                gender = getattr(names, 'geschlecht')
                receiver_gender_list.append(gender)

        if len(receiver_gender_list) < cnt:
            receiver_gender_list.append('n')

    corr_df.loc[corr_df['receiver_gender'] == 'none', 'receiver_gender'] = receiver_gender_list
    print(corr_df[['sender_gender', 'receiver_gender']].head())
    return corr_df

