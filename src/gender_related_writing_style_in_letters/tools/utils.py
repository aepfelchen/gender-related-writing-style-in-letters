
def count_sender_by_year(df):
    num_year_list = []
    w_df = df[df.gender=='Frau']
    w_year_list = w_df['year'].unique()
    w_num_sender = w_df['sender'].nunique(dropna=True)
    w_num_year_dict = {}
    for year in sorted(w_year_list):
        w_year_df = w_df[w_df.year==year]
        w_num_year = w_year_df['sender'].nunique(dropna=True)
        w_num_year_dict.update({year:w_num_year})
    num_year_list.append(w_num_year_dict)
    
    m_df = df[df.gender=='Mann']
    m_year_list = m_df['year'].unique()
    m_num_sender = m_df['sender'].nunique(dropna=True)
    m_num_year_dict = {}
    for year in sorted(m_year_list):
            m_year_df = m_df[m_df.year==year]
            m_num_year = m_year_df['sender'].nunique(dropna=True)
            m_num_year_dict.update({year:m_num_year})
    num_year_list.append(m_num_year_dict)
    print('The number of women in a copus:', w_num_sender)
    print('The number of men in a copus:', m_num_sender)
    print('w_year_dict and m_yaer_dict are created in the list.')
    return num_year_list


def get_ratio_letter_sender(df):
    num_year_list = count_sender_by_year(df)
    letter_year_df = df.groupby(['gender', 'year'])['count'].sum()
    letter_year_df = letter_year_df.reset_index()
    for w_year, w_num in num_year_list[0].items():
        letter_year_df.loc[(letter_year_df.gender == 'Frau')&(letter_year_df.year == w_year), 'ratio'] = round(letter_year_df['count']/w_num, 2)
    for m_year, m_num in num_year_list[1].items():
        letter_year_df.loc[(letter_year_df.gender == 'Mann')&(letter_year_df.year == m_year), 'ratio'] = round(letter_year_df['count']/m_num, 2)
    return letter_year_df