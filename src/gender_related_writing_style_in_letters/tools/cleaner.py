from typing import Optional
import re


def remove_double_spacing(text_list: list[str]) -> list[str]:
    """
    Remove double spacing in text.
    Parameters:
        text_list (list[str]): A list of texts.
    Returns:
        text_list (list[str]): A list of texts with double spacing removed.
    """
    texts_list = [' '.join(text.split()) for text in text_list]
    print(f"Double spacing has been removed.")
    return texts_list


def search_set_word(pattern: str, text_list: list[str]) -> set[list[Optional[str]]]:
    """
    Search for a pattern in a list of texts using a regular expression.
    Parameters:
        pattern (str): The regular expression pattern to search for.
        text (str): The text to search within.
    Returns:
        set(word_list) (set): A set of petterns.
    """
    p = re.compile(pattern)
    word_list = []
    for text in text_list:
        result = p.findall(text)
        word_list.extend(result)
    return set(word_list)


def first_clean_text(clean_spacing_text_list: list[str], removed_string_set: set[str]) -> list[str]:
    """
    """
    splited_text_list = [text.split() for text in clean_spacing_text_list]
    text_list = [] 
    for text in splited_text_list:
        word_list = []
        for word in text:
            if word not in removed_string_set:
                word_list.append(word)
        text = ' '.join(word_list)
        text = ' '.join(text.split())
        text_list.append(text)
    return text_list


def second_clean_text(first_clean_text_list: list[str], first_replaced_string_dict: dict[str:str]) -> list[str]:
    """
    """
    text_list = []
    for text in first_clean_text_list:
        for k, v in first_replaced_string_dict.items():
            text = re.sub(k, v, text)
        text_list.append(text)
    return text_list

def search_word(pattern:str, text:str) -> Optional[str]:
    """
    Search for a word in a text using a regular expression.
    Parameters:
        pattern (str): The regular expression pattern to search for.
        text (str): The text to search within.
    Returns:
        result Optional[str]: A match object if a match is found, None otherwise.
    """
    p = re.compile(pattern)
    result = p.search(text)
    if result:
        return result
    else:
        print(f"No such {pattern} was found.")
        return None