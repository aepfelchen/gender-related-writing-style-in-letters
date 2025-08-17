from os.path import abspath, dirname, join
from math import sqrt

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

import utils

BASE_PATH = abspath(__file__)
ROOT_PATH = dirname(dirname(dirname(dirname(BASE_PATH))))
GRAPH_PATH = join(ROOT_PATH, 'graphs')


def get_table_correspondents(df):
    w_w_df = df[(df.sender_gender == 'w')&(df.receiver_gender == 'w')]
    w_m_df = df[(df.sender_gender == 'w')&(df.receiver_gender == 'm')]
    w_n_df = df[(df.sender_gender == 'w')&(df.receiver_gender == 'n')]
    w_none_df = df[(df.sender_gender == 'w')&(df.receiver_gender == 'none')]
    m_w_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'w')]
    m_m_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'm')]
    m_n_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'n')]
    m_none_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'none')]
    n_w_df = df[(df.sender_gender == 'n')&(df.receiver_gender == 'w')]
    n_m_df = df[(df.sender_gender == 'n')&(df.receiver_gender == 'm')]
    n_n_df = df[(df.sender_gender == 'n')&(df.receiver_gender == 'n')]
    n_none_df = df[(df.sender_gender == 'n')&(df.receiver_gender == 'none')]
    none_w_df = df[(df.sender_gender == 'none')&(df.receiver_gender == 'w')]
    none_m_df = df[(df.sender_gender == 'none')&(df.receiver_gender == 'm')]
    none_n_df = df[(df.sender_gender == 'none')&(df.receiver_gender == 'n')]
    none_none_df = df[(df.sender_gender == 'none')&(df.receiver_gender == 'none')]
    data = {'von Frauen':[w_w_df.shape[0], w_m_df.shape[0], w_n_df.shape[0], w_none_df.shape[0]],
            'von Männern':[m_w_df.shape[0], m_m_df.shape[0], m_n_df.shape[0], m_none_df.shape[0]],
            'von Organisationen':[n_w_df.shape[0], n_m_df.shape[0], n_n_df.shape[0], n_none_df.shape[0]],
            'von Unbekannten':[none_w_df.shape[0], none_m_df.shape[0], none_n_df.shape[0], none_none_df.shape[0]]}
    index_names = ['an Frauen' , 'an Männer', 'an Organisationen', 'an Unbekannte']
    letter_df = pd.DataFrame(data, index=index_names)
    return letter_df


def plot_bar(df):
    w_m_df = df[(df.sender_gender == 'w')&(df.receiver_gender == 'm')]
    m_w_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'w')]
    m_m_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'm')]
    m_n_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'n')]
    m_none_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'none')]
    n_m_df = df[(df.sender_gender == 'n')&(df.receiver_gender == 'm')]
    none_m_df = df[(df.sender_gender == 'none')&(df.receiver_gender == 'm')]

    labels = ['von Männern an Männer', 'von Frauen an Männer',  
              'von Männern an Frauen', 'von Männern an Organisaitionen',
              'von Organisationen an Männer', 'von Männern an Unbekannte',
              'von Unbekannten an Männer']

    values = [m_m_df.shape[0], w_m_df.shape[0],  
              m_w_df.shape[0], m_n_df.shape[0],
              n_m_df.shape[0], m_none_df.shape[0],
              none_m_df.shape[0]]

    colors = ['g', 'b', 'r', 'y', 'c', 'm', 'k']

    fig = plt.figure()
    fig.set_facecolor('w')
    plt.bar(labels, values, color=colors, label=labels)
    plt.xlabel('Geschlecht Absendende/Empfangende', size=8)
    plt.ylabel('Anzahl der Briefe', size=8)
    plt.xticks([])
    plt.legend(loc='upper right', fontsize=8)
    plt.title('Absoluter Anteil weiblicher und männlicher Absendende und Empfangende an deutschen Briefen mit Text', fontsize=8, loc='center')
    plt.savefig(join(GRAPH_PATH, 'Absoluter Anteil weiblicher und männlicher Absendende und Empfangende an deutschen Briefen mit Text.png'), bbox_inches='tight')
    plt.show()


def plot_pie(df):
    w_m_df = df[(df.sender_gender == 'w')&(df.receiver_gender == 'm')]
    m_w_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'w')]
    m_m_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'm')]
    m_n_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'n')]
    m_none_df = df[(df.sender_gender == 'm')&(df.receiver_gender == 'none')]
    n_m_df = df[(df.sender_gender == 'n')&(df.receiver_gender == 'm')]
    none_m_df = df[(df.sender_gender == 'none')&(df.receiver_gender == 'm')]

    labels = ['von Männern an Männer', 'von Frauen an Männer',  
              'von Männern an Frauen', 'von Männern an Organisaitionen',
              'von Organisationen an Männer', 'von Männern an Unbekannte',
              'von Unbekannten an Männer']
    values = [m_m_df.shape[0], w_m_df.shape[0],  
              m_w_df.shape[0], m_n_df.shape[0],
              n_m_df.shape[0], m_none_df.shape[0],
              none_m_df.shape[0]]
    colors = ['g', 'b', 'r', 'y', 'c', 'm', 'k']
    explode = [0.1, 0.1, 0.1, 0.2, 0.2, 0.2, 0.2]

    fig = plt.figure()
    fig.set_facecolor('w')
    ax = fig.add_subplot()
    pie = ax.pie(values, startangle=180, counterclock=False, explode=explode, colors=colors)
    total = np.sum(values)
    threshold = 0.5
    sum_pct = 0
    bbox_props = dict(boxstyle='square', fc='w', ec='w', alpha=0)
    config = dict(arrowprops=dict(arrowstyle='-'), bbox=bbox_props, va='center')
    for i,l in enumerate(labels):
        ang1, ang2 = ax.patches[i].theta1, ax.patches[i].theta2
        center, r = ax.patches[i].center, ax.patches[i].r
        if i < len(labels) - 1:
            sum_pct += float(f'{values[i]/total*100:.2f}')
            text = f'{values[i]/total*100:.2f}%'
        else:
            text = f'{100-sum_pct:.2f}%'

        if values[i]/total*100 < threshold:
            ang = (ang1+ang2)/2
            x = np.cos(np.deg2rad(ang))
            y = np.sin(np.deg2rad(ang))
            horizontalalignment = {-1: "right", 1: "left"}[int(np.sign(x))]
            connectionstyle = "angle,angleA=0,angleB={}".format(ang)
            config["arrowprops"].update({"connectionstyle": connectionstyle})
            ax.annotate(text, xy=(x, y), xytext=(1.3*x, 1.1*y), horizontalalignment=horizontalalignment, **config)
        else:
            x = (r/2)*np.cos(np.pi/180*((ang1+ang2)/2)) + center[0]
            y = (r/2)*np.sin(np.pi/180*((ang1+ang2)/2)) + center[1]
            ax.text(x, y, text, ha='center', va='center', fontsize=10)
        
    plt.legend(pie[0], labels, loc='upper right', fontsize=6)
    plt.title('Relativer Anteil weiblicher und männlicher Absendende und Empfangende an deutschen Briefen mit Text', fontsize=8, loc='center')
    plt.savefig(join(GRAPH_PATH, 'Relativer Anteil weiblicher und männlicher Absendende und Empfangende an deutschen Briefen mit Text.png'), bbox_inches='tight')
    plt.show()


def plot_stacked_bar(df):
    not_aws_w_df = df[(df.sender != 'August Wilhelm von Schlegel')&(df.receiver_gender == 'w')]
    not_aws_m_df = df[(df.sender != 'August Wilhelm von Schlegel')&(df.receiver_gender == 'm')]
    not_aws_n_df = df[(df.sender != 'August Wilhelm von Schlegel')&(df.receiver_gender == 'n')]
    not_aws_none_df = df[(df.sender != 'August Wilhelm von Schlegel')&(df.receiver_gender == 'none')]
    aws_w_df = df[(df.sender == 'August Wilhelm von Schlegel')&(df.receiver_gender == 'w')]
    aws_m_df = df[(df.sender == 'August Wilhelm von Schlegel')&(df.receiver_gender == 'm')]
    aws_n_df = df[(df.sender == 'August Wilhelm von Schlegel')&(df.receiver_gender == 'n')]
    aws_none_df = df[(df.sender == 'August Wilhelm von Schlegel')&(df.receiver_gender == 'none')]

    labels = ['von Männern an Frauen',
              'von Männern an Männer',  
              'von Männern an Organisaitionen',
              'von Männern an Unbekannte']

    values = [not_aws_w_df.shape[0],
              not_aws_m_df.shape[0],
              not_aws_n_df.shape[0],
              not_aws_none_df.shape[0]]

    aws_values = [aws_w_df.shape[0],
                  aws_m_df.shape[0],
                  aws_n_df.shape[0],
                  aws_none_df.shape[0]]

    aws_data = {'Geschlecht Absendende/Empfangende':labels,
                'Anzahl der Briefe ohne AWS':values,
                'Anzahl der Briefe von AWS':aws_values}

    aws_df = pd.DataFrame(aws_data)
    aws_df.plot(kind='bar',
                x='Geschlecht Absendende/Empfangende',
                y=['Anzahl der Briefe ohne AWS', 'Anzahl der Briefe von AWS'],
                stacked=True,
                rot=45)
    plt.savefig(join(GRAPH_PATH, 'Absoluter Anteil männlicher Absendende und AWS an deutschen Briefen.png'), bbox_inches='tight')
    plt.show()


def plot_network(df):
    sender_list = df['sender'].to_list()
    sender_gender_list = df['sender_gender'].to_list()
    sender_gender_dict = {key : value for key, value in zip(sender_list, sender_gender_list)}
    receiver_list = df['receiver'].to_list()
    receiver_gender_list = df['receiver_gender'].to_list()
    receiver_gender_dict = {key : value for key, value in zip(receiver_list, receiver_gender_list)}
    person_gender_dict = {**sender_gender_dict, **receiver_gender_dict}
    corr_df = df[['sender', 'receiver']]
    corr_groupby_df = corr_df.groupby(['sender']).value_counts()
    corr_groupby_df = corr_groupby_df.reset_index()
    corr_groupby_df['weight'] = [c*0.01 for c in corr_groupby_df['count']]

    g = nx.from_pandas_edgelist(corr_groupby_df,
                                source='sender',
                                target='receiver',
                                edge_attr=True,
                                create_using=nx.MultiDiGraph())
    weights = nx.get_edge_attributes(g, 'weight').values()
    node_colors = ['#1f77b4' if person_gender_dict.get(node)=='w' else '#ff7f0e' for node in g.nodes()]

    plt.figure(figsize=(17, 17), dpi=150)
    pos = nx.spring_layout(g, k=5/sqrt(g.order()))
    nx.draw_networkx_nodes(g, pos, node_size=100, node_color=node_colors, alpha=0.4)
    nx.draw_networkx_edges(g, pos, width=list(weights), arrows=True, 
                           arrowsize=5, connectionstyle='arc3', arrowstyle='-|>', alpha=0.7)
    nx.draw_networkx_labels(g, pos, font_family='sans-serif', font_color='black', font_size=4, font_weight='normal')

    plt.title('Netzwerk der Korrespondenzen von \'August Wilhelm von Schlegel\'')
    plt.savefig(join(GRAPH_PATH, 'Netzwerk der Korrespondenzen von \'August Wilhelm von Schlegel\'.png'), bbox_inches='tight')
    plt.show()


def plot_scatter_by_year(df):
    year_corpus_df = df[['sender', 'sender_gender', 'receiver', 'receiver_gender', 'year']]
    year_groupby_df = year_corpus_df.groupby(['sender_gender']).value_counts()
    year_groupby_df = year_groupby_df.reset_index()
    year_groupby_df['color'] = np.where(year_groupby_df['sender_gender'] == 'w', '#1f77b4', '#ff7f0e')
    year_groupby_df['gender'] = np.where(year_groupby_df['sender_gender'] == 'w', 'Frau', 'Mann')
    letter_year_df = utils.get_ratio_letter_sender(year_groupby_df)
    fig, ax = plt.subplots(figsize=(10, 6))
    for label, data in letter_year_df.groupby('gender'):
        ax.plot(data['year'], data['count'], label=label, alpha=0.5, marker='o', linestyle='--')
        xlabels = np.arange(data['year'].min()-1, data['year'].max()+1, 1)
        ax.set_xticks(xlabels)
        ax.set_xticklabels(xlabels, rotation=90, horizontalalignment='center', fontsize=8)
        ax.set_xlabel('Jahre')
        ax.set_ylabel('Anzahl der Korrespondenzen')
        ax.set_title('Anzahl der Korrespondenzen pro Jahr')
    
    ax.legend(loc='upper left')
    plt.savefig(join(GRAPH_PATH, 'Anzahl der Korrespondenzen pro Jahr.png'), bbox_inches='tight')
    fig.show()


def plot_scatter_by_gender(df):
    year_corpus_df = df[['sender', 'sender_gender', 'receiver', 'receiver_gender', 'year']]
    year_groupby_df = year_corpus_df.groupby(['sender_gender']).value_counts()
    year_groupby_df = year_groupby_df.reset_index()
    year_groupby_df['color'] = np.where(year_groupby_df['sender_gender'] == 'w', '#1f77b4', '#ff7f0e')
    year_groupby_df['gender'] = np.where(year_groupby_df['sender_gender'] == 'w', 'Frau', 'Mann')

    fig, ax = plt.subplots(figsize=(10, 6))
    for label, data in year_groupby_df.groupby('gender'):
        ax.scatter(data['year'], data['count'], label=label, color=data['color'], alpha=0.5)
        xlabels = np.arange(data['year'].min()-1, data['year'].max()+1, 1)
        ax.set_xticks(xlabels)
        ax.set_xticklabels(xlabels, rotation=90, horizontalalignment='center', fontsize=8)
        ax.set_xlabel('Jahre')
        ax.set_ylabel('Anzahl der Korrespondenzen pro Person')
        ax.set_title('Anzahl der Korrespondenzen pro Person nach Gender')

    ax.legend(loc='upper left')
    plt.savefig(join(GRAPH_PATH, 'Anzahl der Korrespondenzen pro Person nach Gender.png'), bbox_inches='tight')
    fig.show()


def plot_metadata_people(df):
    person_corpus_df = df[['sender_gender', 'number_of_register_person', 'year']]
    person_corpus_df['color'] = np.where(person_corpus_df['sender_gender'] == 'w', '#1f77b4', '#ff7f0e')
    person_corpus_df['gender'] = np.where(person_corpus_df['sender_gender'] == 'w', 'Frau', 'Mann')

    fig, ax = plt.subplots(figsize=(10, 6))
    for label, data in person_corpus_df.groupby('gender'):
        ax.scatter(data['year'], data['number_of_register_person'], label=label, 
                   color=data['color'], alpha=0.5)
        xlabels = np.arange(data['year'].min()-1, data['year'].max()+1, 1)
        ax.set_xticks(xlabels)
        ax.set_xticklabels(xlabels, rotation=90, horizontalalignment='center', fontsize=8)
        ax.set_xlabel('Jahre')
        ax.set_ylabel('Anzahl der im Text erwähnten Personen')
        ax.set_title('Anzahl der im Text erwähnten Personen pro Brief')

    ax.legend(loc='upper right')
    plt.savefig(join(GRAPH_PATH, 'Anzahl der im Text erwähnten Personen pro Brief.png'), bbox_inches='tight')
    fig.show()


def plot_metadata_organisation(df):
    organisation_corpus_df = df[['sender_gender', 'number_of_register_organisation', 'year']]
    organisation_corpus_df['color'] = np.where(organisation_corpus_df['sender_gender'] == 'w', '#1f77b4', '#ff7f0e')
    organisation_corpus_df['gender'] = np.where(organisation_corpus_df['sender_gender'] == 'w', 'Frau', 'Mann')

    fig, ax = plt.subplots(figsize=(10, 6))
    for label, data in organisation_corpus_df.groupby('gender'):
        ax.scatter(data['year'], data['number_of_register_organisation'], label=label, 
                   color=data['color'], alpha=0.5)
        xlabels = np.arange(data['year'].min()-1, data['year'].max()+1, 1)
        ax.set_xticks(xlabels)
        ax.set_xticklabels(xlabels, rotation=90, horizontalalignment='center', fontsize=8)
        ax.set_xlabel('Jahre')
        ax.set_ylabel('Anzahl der im Text erwähnten Organisationen')
        ax.set_title('Anzahl der im Text erwähnten Organisationen pro Brief')

    ax.legend(loc='upper left')
    plt.savefig(join(GRAPH_PATH, 'Anzahl der im Text erwähnten Organisationen pro Brief.png'), bbox_inches='tight')
    fig.show()


def plot_metadata_place(df):
    place_corpus_df = df[['sender_gender', 'number_of_register_place', 'year']]
    place_corpus_df['color'] = np.where(place_corpus_df['sender_gender'] == 'w', '#1f77b4', '#ff7f0e')
    place_corpus_df['gender'] = np.where(place_corpus_df['sender_gender'] == 'w', 'Frau', 'Mann')

    fig, ax = plt.subplots(figsize=(10, 6))
    for label, data in place_corpus_df.groupby('gender'):
        ax.scatter(data['year'], data['number_of_register_place'], label=label, 
                   color=data['color'], alpha=0.5)
        xlabels = np.arange(data['year'].min()-1, data['year'].max()+1, 1)
        ax.set_xticks(xlabels)
        ax.set_xticklabels(xlabels, rotation=90, horizontalalignment='center', fontsize=8)
        ax.set_xlabel('Jahre')
        ax.set_ylabel('Anzahl der im Text erwähnten Orte')
        ax.set_title('Anzahl der im Text erwähnten Orte pro Brief')

    ax.legend(loc='upper right')
    plt.savefig(join(GRAPH_PATH, 'Anzahl der im Text erwähnten Orte pro Brief.png'), bbox_inches='tight')
    fig.show()


def plot_metadata_work(df):
    work_corpus_df = df[['sender_gender', 'number_of_register_work', 'year']]
    work_corpus_df = work_corpus_df[work_corpus_df.year != 1900]
    work_corpus_df['color'] = np.where(work_corpus_df['sender_gender'] == 'w', '#1f77b4', '#ff7f0e')
    work_corpus_df['gender'] = np.where(work_corpus_df['sender_gender'] == 'w', 'Frau', 'Mann')

    fig, ax = plt.subplots(figsize=(10, 6))
    for label, data in work_corpus_df.groupby('gender'):
        ax.scatter(data['year'], data['number_of_register_work'], label=label, 
                   color=data['color'], alpha=0.5)
        xlabels = np.arange(data['year'].min()-1, data['year'].max()+1, 1)
        ax.set_xticks(xlabels)
        ax.set_xticklabels(xlabels, rotation=90, horizontalalignment='center', fontsize=8)
        ax.set_xlabel('Jahre')
        ax.set_ylabel('Anzahl der im Text erwähnten Werke')
        ax.set_title('Anzahl der im Text erwähnten Werke pro Brief')

    ax.legend(loc='upper right')
    plt.savefig(join(GRAPH_PATH, 'Anzahl der im Text erwähnten Werke pro Brief.png'), bbox_inches='tight')
    fig.show()