# Gender related writing style in letters
Using the correspondence of August Wilhelm Schlegel as a corpus, this project aims to analyze the writing of women and men within the social and cultural context of the period. These results are used for my master's thesis.

# Data
- The source data come from the collection of letters from the KAWS (*Digital Edition of August Wilhelm Schlegel's Correspondence*) project (https://august-wilhelm-schlegel.de/briefedigital/).
- For gender identification, GND data and open data from Cologne are used.
    - GND (https://hub.culturegraph.org/).
    - open data (https://offenedaten-koeln.de/).

# Literature
- August Wilhelm Schlegel: Digitale Edition der Korrespondenz. Hg. von Jochen Strobel und Claudia Bamberg. Dresden, Marburg, Trier 2014–2020; https://august-wilhelm-schlegel.de.

# Citation
If you use this project in your research, please cite it as follows:
```
Park, Gwanghun (2024). Stilometrische Analyse zur Korrelation von Brief und Geschlecht um 1800 am Beispiel der Edition der Korrespondenz August Wilhelm Schlegels https://aepfelchen.github.io/publication/.
```

# Directory structure
```
├── graphs: Results based on metadata.
├── src
│   ├── tools
│   │   ├── __init__.py
│   │   ├── anlaysing.py: To analyze texts by using descriptive statistics and POS tagging.
│   │   ├── cleaner.py: To remove unnecessary noise from texts.
│   │   ├── gender.py: To generate gender metadata for each correspondent. 
│   │   ├── gnd_extraction.py: To extract GND info.
│   │   ├── kaws_extraction.py: To extract letters data.
│   │   ├── language.py: To generate language metadata for each text.
│   │   ├── utils.py: To perform other roles.
│   │   ├── visualization.py: To visualize metadata, in order to understand the data structure.
│   ├── __init__.py
│   ├── data_extraction.ipynb: Extract letters data and their metadata from source data.
│   ├── data_matching_by_gender.ipynb: Extract GND data to match names with gender.
│   ├── data_matching_by_language.ipynb: Generate langauge metadata for each text to match texts with language.
│   ├── metadata_analysis.ipynb: Analyze metadata in letters.
│   ├── text_analysis.ipynb: The main file for this project.
│   ├── text_cleaning.ipynb: Remove unnecessary noise from texts.
├── tests
│   ├── __init__.py
├── .gitignore: Git ignore file.
├── LICENSE.md: Project license file.
├── poetry.lock: Poetry lock file.
├── pyproject.toml: Project configuration file.
└── README.md: This file.
```
# License
This project is licensed under the CC-BY-SA-4.0 license. See the [LICENSE.md](LICENSE.md) file for details.
