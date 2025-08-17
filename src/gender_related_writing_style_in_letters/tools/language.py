from os.path import abspath, dirname, join

import fasttext
import pandas as pd
import numpy as np

BASE_PATH = abspath(__file__)
ROOT_PATH = dirname(dirname(dirname(dirname(BASE_PATH))))
RESOURCE_PATH = join(ROOT_PATH, 'resources')


class LanguageIdentification:

    def __init__(self):
        pretrained_language_model = join(RESOURCE_PATH, 'lid.176.bin')
        self.model = fasttext.load_model(pretrained_language_model)

    def predict_language(self, text):
        """
        Predict the language of a given text.
        Parameters:
            text: The text to analyze.
        Returns:
            prediction (tuple): A tuple containing the predicted language and its probability.
        """
        text = text.strip()
        predictions = self.model.predict(text, k=2) 
        return predictions
    

def get_language(corr_df: pd.DataFrame, model: LanguageIdentification):
    """
    Get the predicted language for each text entry in the DataFrame.
    Parameters:
        corr_df (pd.DataFrame): The DataFrame containing text data.
        model (LanguageIdentification): The language identification model.
    Returns:
        corr_df (pd.DataFrame): The updated DataFrame with language codes.
    """
    language_list = []
    for text in corr_df.text:
        language = model.predict_language(text)
        language_list.append(language[0][0])
    corr_df['language'] = language_list
    print(f"Language distribution:\n{corr_df.language.value_counts()}")
    return corr_df