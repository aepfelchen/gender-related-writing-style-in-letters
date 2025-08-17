from os import listdir
from os.path import abspath, dirname, join
import xml.etree.ElementTree as ET

import pandas as pd

BASE_PATH = abspath(__file__)
ROOT_PATH = dirname(dirname(dirname(dirname(BASE_PATH))))
NSMAP = {'tei':'http://www.tei-c.org/ns/1.0'}
RESOURCE_PATH = join(ROOT_PATH, 'resources')


def extract_letters_info(file_path: str) -> list:
    """
    Extract letters from KAWS XML files.
    Parameters:
        file_path (str): The path to the KAWS XML file to process.
    Returns:
        letters (list[list[str]]): A list of lists containing extracted letter data.
        cnt_person_list (list[str]): A list of counts of persons mentioned in the letters.
        cnt_place_list (list[str]): A list of counts of places mentioned in the letters.
        gnd_list (list[str]): A list of GND identifiers for persons mentioned in the letters.
    """
    letters = []
    gnd_list = []
    cnt_person_list = []
    cnt_place_list = []
    for cnt, file in enumerate(file_list := listdir(file_path)):
        print(f"The number of letters processed is {cnt/len(file_list):.2%}.", end='\r')
        if 'AWS' in file:
            letter = []
            people_list = []
            places_list = []
            try:
                tree = ET.parse(join(file_path, file))
                root = tree.getroot()
            except:
                print(f"xml.etree.ElementTree.ParseError: mismatched tag: {file}")
                pass

            filename = file.split('.')[0]

            for correspAction in root.findall('.//tei:correspAction', NSMAP):        
                person_list = []
                place_list = []
                date_list = []
                for infos in correspAction:
                    if infos.tag == '{http://www.tei-c.org/ns/1.0}persName':
                        person_list.append(infos.text)
                        gnd_list.append(infos.attrib.get('ref'))
                    elif infos.tag == '{http://www.tei-c.org/ns/1.0}placeName':
                        place_list.append(infos.text)
                    elif infos.tag == '{http://www.tei-c.org/ns/1.0}date':
                        date_list.append(infos.attrib.get('when'))
                    else:
                        continue

                letter.append(person_list)
                letter.append(place_list)
                people_list.extend(person_list)
                places_list.extend(place_list)
                letter.append(date_list)
            del letter[-1]

            text_list = []
            title_list = []
            for p in root.findall('.//tei:p', NSMAP):
                fulltext = ' '.join(s for s in p.itertext())
                for titles in p:
                    for title in titles:
                        if title.tag == '{http://www.tei-c.org/ns/1.0}title':
                            title_list.append(title.text)
                note_set = set(title_list)
                for note in note_set:
                    fulltext = fulltext.replace(note, '')
                text_list.append(fulltext)
                person_list = []
                org_list = []
                work_list = []
                place_list = []
            
                for infos in p:
                    if infos.tag == '{http://www.tei-c.org/ns/1.0}persName':
                        person_list.append(infos.attrib.get('key'))
                    elif infos.tag == '{http://www.tei-c.org/ns/1.0}orgName':
                        org_list.append(infos.attrib.get('key'))
                    elif infos.tag == '{http://www.tei-c.org/ns/1.0}name':
                        work_list.append(infos.attrib.get('key'))
                    elif infos.tag == '{http://www.tei-c.org/ns/1.0}placeName':
                        place_list.append(infos.attrib.get('key'))
                    else:
                        continue

            if len(letter[0]) == 1 and len(letter[3]) == 1:
                temp = []
                temp.append(filename)
                temp.extend(letter[0])
                if len(letter[1]) == 1:
                    temp.extend(letter[1])
                elif len(letter[1]) > 1:
                    temp.append(letter[1])
                else:
                    temp.append('none')
                temp.extend(letter[2])
                temp.extend(letter[3])
                if len(letter[4]) == 1:
                    temp.extend(letter[4])
                elif len(letter[4]) > 1:
                    temp.append(letter[4])
                else:
                    temp.append('none')
                if len(text_list) == 1:
                    temp.extend(text_list)
                else:
                    temp.append('none')
                temp.append(len(person_list))
                temp.append(len(org_list))
                temp.append(len(work_list))
                temp.append(len(place_list))
                letters.append(temp)
            else:
                continue
            
            cnt_person_list.extend(people_list)
            cnt_place_list.extend(places_list)
    print(f"The number of people in all latters is {len(set(cnt_person_list))}.")
    print(f"The number of places in all latters is {len(set(cnt_place_list))}.")
    print(f"The number of all letters as copus is {len(letters)}.")
    return letters, cnt_person_list, cnt_place_list, gnd_list


def save_letters_to_csv(letters: list[list[str]]):
    """
    Save the extracted letter data to a CSV file.
    Parameters:
        letters (list[list[str]]): A list of lists containing the extracted data for each letter.
    """
    pd.DataFrame(letters).to_csv(join(RESOURCE_PATH, 'kaws_correspondence.csv'),
              sep=';',
              index=False,
              header=['letter_name', 'sender', 'dispatch', 'date', 'receiver', 'receipt', 'text', 
                      'number_of_register_person', 'number_of_register_organisation', 
                      'number_of_register_work', 'number_of_register_place'],
              encoding='utf-8')
    print(f"The csv file 'kaws_correspondence.csv' has been created.")
    print(f"The data frame is organized into {pd.DataFrame(letters).shape[0]} rows and {pd.DataFrame(letters).shape[1]} columns.")


def save_people_to_txt(cnt_person_list: list[str]) -> None:
    """
    Save the list of unique person names to a text file.
    Parameters:
        cnt_person_list (list): A list of person names to save.
    """
    person_set = set(cnt_person_list)
    person_list = sorted(list(person_set))
    person_txt_file = join(RESOURCE_PATH, 'kaws_person.txt')
    with open(person_txt_file, 'w+', encoding='utf-8') as f:
        for person in person_list:
            f.write(person + '\n')
    print(f"The unique person names have been saved to 'kaws_person.txt'.")


def save_places_to_txt(cnt_place_list: list[str]) -> None:
    """
    Save the list of unique place names to a text file.
    Parameters:
        cnt_place_list (list): A list of place names to save.
    """
    place_set = set(cnt_place_list)
    place_list = sorted(list(place_set))
    place_txt_file = join(RESOURCE_PATH, 'kaws_place.txt')
    with open(place_txt_file, 'w+', encoding='utf-8') as f:
        for place in place_list:
            f.write(place + '\n')
    print(f"The unique place names have been saved to 'kaws_place.txt'.")
