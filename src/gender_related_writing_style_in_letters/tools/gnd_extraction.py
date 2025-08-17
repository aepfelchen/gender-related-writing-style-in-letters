from os.path import abspath, dirname, join

import requests
import pandas as pd

BASE_PATH = abspath(__file__)
ROOT_PATH = dirname(dirname(dirname(dirname(BASE_PATH))))
RESOURCE_PATH = join(ROOT_PATH, 'resources')

class Person():
    def __init__(self, persID, persType, license, preferredName, variantName,
                 dateOfBirth, dateOfDeath, gender, placeOfBirth, placeOfDeath, placeOfActivity,
                 professionOrOccupation, biographicalOrHistoricalInformation, familialRelationship, relatedPerson):
        self.persID = persID
        self.persType = persType
        self.license = license
        self.preferredName = preferredName
        self.variantName = variantName
        self.dateOfBirth = dateOfBirth
        self.dateOfDeath = dateOfDeath
        self.gender = gender
        self.placeOfBirth = placeOfBirth
        self.placeOfDeath = placeOfDeath
        self.placeOfActivity = placeOfActivity
        self.professionOrOccupation = professionOrOccupation
        self.biographicalOrHistoricalInformation = biographicalOrHistoricalInformation
        self.familialRelationship = familialRelationship
        self.relatedPerson = relatedPerson

    
def extract_gnd_info(gnd_list: list[str]) -> list[Person]:
    """
    Search and extract GND information from Culturegraph-Hub using the GND identifier.
    Parameters:
        gnd_list (list[str]): A list of GND identifiers for persons mentioned in the letters.
    Returns:
        people (list[Person]): A list of Person objects containing information identified by the GND identifier.
    """
    gnd_set = set(gnd_list)
    if None in gnd_set:
        gnd_set.discard(None)
    gnd_list = list(gnd_set)
    people = []
    for cnt, gnd in enumerate(gnd_list):
        print(f"The number of gnds processed is {cnt/len(gnd_list):.2%}.", end='\r')
        id = gnd.split('/')[-1].strip()
        url = "https://hub.culturegraph.org/entityfacts/" + id
        response = requests.get(url)

        persID = "no value"
        persType = "no value"
        license = "no value"
        preferredName = "no value"
        variantName = ["no value"]
        dateOfBirth = "no value"
        dateOfDeath = "no value"
        gender = "no value"
        placeOfBirth = [{'@id': 'no value', 'preferredName': 'no value'}]
        placeOfDeath = [{'@id': 'no value', 'preferredName': 'no value'}]
        placeOfActivity = [{'@id': 'no value', 'preferredName': 'no value'}]
        professionOrOccupation = [{'@id': 'no value', 'preferredName': 'no value'}]
        biographicalOrHistoricalInformation = "no value"
        familialRelationship = [{'@id': 'no value', 'relationship': 'no value', 'preferredName': 'no value'}]
        relatedPerson = [{'@id': 'no value', 'relationship': 'no value', 'preferredName': 'no value'}]

        if response.status_code == 404:
            print(f"404 Not Found: {gnd}")
        elif response.status_code == 200:
            if '@id' in response.json():
                persID = response.json()['@id']
        
            if '@type' in response.json():
                persType = response.json()['@type']
          
            if 'license' in response.json():
                license = response.json()['describedBy']['license']
            
            if 'preferredName' in response.json():
                preferredName = response.json()['preferredName']
            
            if 'variantName' in response.json():
                variantName = response.json()['variantName']
            
            if 'dateOfBirth' in response.json():
                dateOfBirth = response.json()['dateOfBirth']
            
            if 'dateOfDeath' in response.json():
                dateOfDeath = response.json()['dateOfDeath']
            
            if 'gender' in response.json():
                gender = response.json()['gender']['label']
            
            if 'placeOfBirth' in response.json():
                placeOfBirth = response.json()['placeOfBirth']
            
            if 'placeOfDeath' in response.json():
                placeOfDeath = response.json()['placeOfDeath']
            
            if 'placeOfActivity' in response.json():
                placeOfActivity = response.json()['placeOfActivity']
            
            if 'professionOrOccupation' in response.json():
                professionOrOccupation = response.json()['professionOrOccupation']
            
            if 'biographicalOrHistoricalInformation' in response.json():
                biographicalOrHistoricalInformation = response.json()['biographicalOrHistoricalInformation']
            
            if 'familialRelationship' in response.json():
                familialRelationship = response.json()['familialRelationship']
            
            if 'relatedPerson' in response.json():
                relatedPerson = response.json()['relatedPerson']
        else:
            print(f"status code: {response.status_code}")

        person = Person(persID, persType, license, preferredName, variantName,
                        dateOfBirth, dateOfDeath, gender, placeOfBirth, placeOfDeath, placeOfActivity,
                        professionOrOccupation, biographicalOrHistoricalInformation, familialRelationship, relatedPerson)
        people.append(person)
    print(f"The number of all people is {len(people)}.")
    return people


def save_people_to_csv(people: list[Person]) -> None:
    """
    Save the extracted person data to a CSV file.
    Parameters:
        people (list): A list of Person objects containing the extracted data.
    """
    rows = []
    for person in people:
        row = []
        row.append(person.persID)
        row.append(person.persType)
        row.append(person.license)
        row.append(person.preferredName)
        row.append(person.variantName)
        row.append(person.dateOfBirth)
        row.append(person.dateOfDeath)
        row.append(person.gender)
        row.append(person.biographicalOrHistoricalInformation)
        rows.append(row)
    gnd_df = pd.DataFrame(rows)
    gnd_df.to_csv(join(RESOURCE_PATH, 'kaws_gnd_entityfacts.csv'),
                  sep=';',
                  index=False,
                  header=['gnd-url', 'persType', 'license', 'preferredName', 'variantName',
                          'dateOfBirth', 'dateOfDeath', 'gender', 'biographicalOrHistoricalInformation'],
                  encoding='utf-8')
    print(f"The csv file 'kaws_gnd_entityfacts' has been created.")
    print(f"The data frame is organized into {gnd_df.shape[0]} rows and {gnd_df.shape[1]} columns.")
        