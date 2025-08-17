from math import sqrt
from collections import Counter
import re

import pandas as pd
from numpy import dot
from HanTa import HanoverTagger as ht
from nltk.tokenize import word_tokenize, sent_tokenize
from scipy.stats import shapiro, normaltest, kstest

import cleaner

tagger = ht.HanoverTagger('morphmodel_ger.pgz')


def length_sent(text_list):
    num_sent_list = []
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        num_sent_list.append(len(sentences))
    return num_sent_list


def mean(text_list):
    num_sentences = 0
    num_words = 0
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        words = word_tokenize(text, 'german')
        num_sentences += len(sentences)
        num_words += len(words)
    return num_sentences / len(text_list)


def median(text_list):
    num_sent_list = []
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        num_sent_list.append(len(sentences))
    n = len(num_sent_list)
    sorted_num_sent_list = sorted(num_sent_list)
    midpoint = n // 2
    if n % 2 == 1:
        return midpoint
    else:
        low = midpoint - 1
        high = midpoint
        return (sorted_num_sent_list[low] + sorted_num_sent_list[high]) / 2


def mode(text_list):
    num_sent_list = []
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        num_sent_list.append(len(sentences))
    count = Counter(num_sent_list)
    mode = count.most_common(1)
    return mode[0][0]


def length_sent_range(text_list):
    num_sent_list = []
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        num_sent_list.append(len(sentences))
    return max(num_sent_list),  min(num_sent_list)


def quantile(text_list, percentage):
    num_sent_list = []
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        num_sent_list.append(len(sentences))
    p_index = int(percentage * len(num_sent_list))
    return sorted(num_sent_list)[p_index]


def interquartile_range(text_list):
    return quantile(text_list, 0.75), quantile(text_list, 0.25)


def dot(v,w):
    return sum(v_i * w_i for v_i, w_i in zip (v,w))


def sum_of_squares(v):
    return dot(v,v)


def de_mean(text_list):
    num_sent_list = []
    for text in text_list:
        sentences = sent_tokenize(text, 'german')
        num_sent_list.append(len(sentences))
    x_bar = int(mean(text_list))
    return [x_i - x_bar for x_i in num_sent_list]


def variance(text_list):
    n = len(text_list)
    deviations = de_mean(text_list)
    return sum_of_squares(deviations) / (n-1)
    

def standard_deviation(text_list):
  return sqrt(variance(text_list))


def get_descriptive_statistics(text_list):
    res_mean = mean(text_list)
    print(f"The mean of the number of sentences per document: {res_mean}")
    res_median = median(text_list)
    print(f"The median of the number of sentences: {res_median}")
    res_mode = mode(text_list)
    print(f"The mode of the number of sentences: {res_mode}")
    res_max, res_min = length_sent_range(text_list)
    print(f"the max number of sentences ({res_max}) - the min number of sentensces ({res_min}): {res_max - res_min}")
    res_top, res_bottom = interquartile_range(text_list)
    print(f"Range difference between normal data excluding outliers (top and bottom 25%): {res_top - res_bottom}")
    res_variance = variance(text_list)
    print(f"The variance: {res_variance}")
    res_standard_deviation = standard_deviation(text_list)
    print(f"The standard deviation: {res_standard_deviation}")

def shapiro_test(data):
    stat, p = shapiro(data)
    print(f"Shapiro-Wilk test:")
    print(f"\tstat={stat:.3f}, p={p:.3f}")
    if p > 0.05:
        print(f"\tProbably Gaussian")
    else:
        print(f"\tProbably not Gaussian")


def ks_test(data):
    stat, p = kstest(data, 'norm')
    print(f"Kolmogorov-Smirnov test:")
    print(f"\tstat={stat:.3f}, p={p:.3f}")
    if p > 0.05:
        print(f"\tProbably Gaussian")
    else:
        print(f"\tProbably not Gaussian")


def k_squared_test(data):
    stat, p = normaltest(data)
    print(f"Chi-squared test:")
    print(f"\tstat={stat:.3f}, p={p:.3f}")
    if p > 0.05:
        print(f"\tProbably Gaussian")
    else:
        print(f"\tProbably not Gaussian")


def get_length_char(text_list):
    length = 0
    num = len(text_list)
    for text in text_list:
        length += len(text)
    avg = length/num
    return length, num, avg


def count_interpunction(text_list):
    interpunction_pos_list = ['$,', '$.', '$(']
    interpunction_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        sentences = sent_tokenize(text, 'german')
        for sent in sentences:
            words = word_tokenize(sent, 'german')
            lemmata = tagger.tag_sent(words)
            for lemma in lemmata:
                if lemma[-1] in interpunction_pos_list:
                    interpunction_list.append(lemma[1])
    return Counter(interpunction_list)


def count_gedankenstrich(text_list):
    target_list = ['–']
    gedankenstrich_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        sentences = sent_tokenize(text, 'german')
        for sent in sentences:
            words = word_tokenize(sent, 'german')
            lemmata = tagger.tag_sent(words)
            for lemma in lemmata:
                if lemma[0] in target_list:
                    gedankenstrich_list.append(lemma[1])
    return Counter(gedankenstrich_list)


def count_bindestrich(text_list):
    pattern = r'\s\w+-\w+\s'
    bindestrich_list = cleaner.search_set_word(pattern, text_list)
    print(f"The number of hyphens is {len(bindestrich_list)}.")


def count_conjunction(text_list):
    subjunktion_mit_zu_infinitiv = ['KOUI']
    subjunktion_mit_satz = ['KOUS']
    konjunktion = ['KON']
    vergleichspartikel_ohne_satz = ['KOKOM']
    subjunktion_mit_zu_infinitiv_list = []
    subjunktion_mit_satz_list = []
    konjunktion_list = []
    vergleichspartikel_ohne_satz_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        sentences = sent_tokenize(text, 'german')
        for sent in sentences:
            words = word_tokenize(sent, 'german')
            lemmata = tagger.tag_sent(words)
            for lemma in lemmata:
                if lemma[-1] in subjunktion_mit_zu_infinitiv:
                    subjunktion_mit_zu_infinitiv_list.append(lemma[1])
                elif lemma[-1] in subjunktion_mit_satz:
                    subjunktion_mit_satz_list.append(lemma[1])
                elif lemma[-1] in konjunktion:
                    konjunktion_list.append(lemma[1])
                elif lemma[-1] in vergleichspartikel_ohne_satz:
                    vergleichspartikel_ohne_satz_list.append(lemma[1])
    return Counter(subjunktion_mit_zu_infinitiv_list), Counter(subjunktion_mit_satz_list), Counter(konjunktion_list), Counter(vergleichspartikel_ohne_satz_list)


def count_modalverb(text_list):
    waere_list = [
        'wäre', 'wärst', 'wären', 'wärt', 'wär', 'waere', 'waerst', 'waeren', 'waert', 'waer',
        'Wäre', 'Wärst', 'Wären', 'Wärt', 'Wär', 'Waere', 'Waerst', 'Waeren', 'Waert', 'Waer',
        'WÄRE', 'WÄRST', 'WÄREN', 'WÄRET', 'WÄR', 'WAERE', 'WAERST', 'WAEREN', 'WAERET', 'WAER'
    ]

    haette_list = [
        'hätte', 'hättest', 'hätten', 'hättet', 'hätt', 'haette', 'haettest', 'haetten', 'haettet', 'haett',
        'Hätte', 'Hättest', 'Hätten', 'Hättet', 'Hätt', 'Haette', 'Haettest', 'Haetten', 'Haettet', 'Haett',
        'HÄTTE', 'HÄTTEST', 'HÄTTEN', 'HÄTTET', 'HÄTT', 'HAETTE', 'HAETTEST', 'HAETTEN', 'HAETTET', 'HAETT'
    ]

    braeuchte_list = [
        'bräuchte', 'bräuchtest', 'bräuchten', 'bräuchtet', 'bräucht',
        'braeuchte', 'braeuchtest', 'braeuchten', 'braeuchtet', 'braeucht',
        'Bräuchte', 'Bräuchtest', 'Bräuchten', 'Bräuchtet', 'Bräucht',
        'Braeuchte', 'Braeuchtest', 'Braeuchten', 'Braeuchtet', 'Braeucht',
        'BRÄUCHTE', 'BRÄUCHTEST', 'BRÄUCHTEN', 'BRÄUCHTET', 'BRÄUCHT',
        'BRAEUCHTE', 'BRAEUCHTEST', 'BRAEUCHTEN', 'BRAEUCHTET', 'BRAEUCHT',
    ]

    wuerde_list = [
        'würde', 'würdest', 'würden', 'würdet', 'würd', 'wuerde', 'wuerdest', 'wuerden', 'wuerdet', 'wuerd',
        'Würde', 'Würdest', 'Würden', 'Würdet', 'Würd', 'Wuerde', 'Wuerdest', 'Wuerden', 'Wuerdet', 'Wuerd',
        'WÜRDE', 'WÜRDEST', 'WÜRDEN', 'WÜRDET', 'WÜRD', 'WUERDE', 'WUERDEST', 'WUERDEN', 'WUERDET', 'WUERD'
    ]

    muesste_list = [
        'müsste', 'müsstest', 'müssten', 'müsstet', 'müsst', 'muesste', 'muesstest', 'muessten', 'muesstet', 'muesst',
        'müßte', 'müßtest', 'müßten', 'müßtet', 'müßt', 'mueßte', 'mueßtest', 'mueßten', 'mueßtet', 'mueßt',
        'Müsste', 'Müsstest', 'Müssten', 'Müsstet', 'Müsst', 'Muesste', 'Muesstest', 'Muessten', 'Muesstet', 'Muesst',
        'Müßte', 'Müßtest', 'Müßten', 'Müßtet', 'Müßt', 'Mueßte', 'Mueßtest', 'Mueßten', 'Mueßtet', 'Mueßt',
        'MÜSSTE', 'MÜSSTEST', 'MÜSSTEN', 'MÜSSTET', 'MÜSST', 'MUESSTE', 'MUESSTEST', 'MUESSTEN', 'MUESSTET', 'MUESST',
        'MÜßTE', 'MÜßTEST', 'MÜßTEN', 'MÜßTET', 'MÜßT', 'MUEßTE', 'MUEßTEST', 'MUEßTEN', 'MUEßTET', 'MUEßT'
    ]

    koennte_list = [
        'könnte', 'könntest', 'könnten', 'könntet', 'könnt', 'koennte', 'koenntest', 'koennten', 'koenntet', 'koennt',
        'Könnte', 'Könntest', 'Könnten', 'Könntet', 'Könnt', 'Koennte', 'Koenntest', 'Koennten', 'Koenntet', 'Koennt',
        'KÖNNTE', 'KÖNNTEST', 'KÖNNTEN', 'KÖNNTET', 'KÖNNT', 'KOENNTE', 'KOENNTEST', 'KOENNTEN', 'KOENNTET', 'KOENNT'
    ]

    wollte_list = [
        'wollte', 'wolltest', 'wollten', 'wolltet', 'wollt', 'Wollte', 'Wolltest', 'Wollten', 'Wolltet', 'Wollt',
        'WOLLTE', 'WOLLTEST', 'WOLLTEN', 'WOLLTET', 'WOLLT'
    ]

    duerfte_list = [
        'dürfte', 'dürftest', 'dürften', 'dürftet', 'dürft', 'duerfte', 'duerftest', 'duerften', 'duerftet', 'duerft',
        'Dürfte', 'Dürftest', 'Dürften', 'Dürftet', 'Dürft', 'Duerfte', 'Duerftest', 'Duerften', 'Duerftet', 'Duerft',
        'DÜRFTE', 'DÜRFTEST', 'DÜRFTEN', 'DÜRFTET', 'DÜRFT', 'DUERFTE', 'DUERFTEST', 'DUERFTEN', 'DUERFTET', 'DUERFT'
    ]

    moechte_list = [
        'möchte', 'möchtest', 'möchten', 'möchtet', 'möcht', 'moechte', 'moechtest', 'moechten', 'moechtet', 'moecht',
        'Möchte', 'Möchtest', 'Möchten', 'Möchtet', 'Möcht', 'Moechte', 'Moechtest', 'Moechten', 'Moechtet', 'Moecht',
        'MÖCHTE', 'MÖCHTEST', 'MÖCHTEN', 'MÖCHTET', 'MÖCHT', 'MOECHTE', 'MOECHTEST', 'MOECHTEN', 'MOECHTET', 'MOECHT'
    ]

    sollte_list = [
        'sollte', 'solltest', 'sollten', 'solltet', 'sollt', 'Sollte', 'Solltest', 'Sollten', 'Solltet', 'Sollt',
        'SOLLTE', 'SOLLTEST', 'SOLLTEN', 'SOLLTET', 'SOLLT'
    ]

    target_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        words = word_tokenize(text, 'german')
        for word in words:
            if word in waere_list:
                target_list.append('wäre')
            elif word in haette_list:
                target_list.append('hätte')
            elif word in braeuchte_list:
                target_list.append('bräuchte')
            elif word in wuerde_list:
                target_list.append('würde')
            elif word in muesste_list:
                target_list.append('müsste')
            elif word in koennte_list:
                target_list.append('könnte')
            elif word in wollte_list:
                target_list.append('würde')
            elif word in duerfte_list:
                target_list.append('dürfte')
            elif word in moechte_list:
                target_list.append('möchte')
            elif word in sollte_list:
                target_list.append('sollte')
    return Counter(target_list)


def count_adjective_adverb(text_list):
    adjective_pos_list = ['ADJ(A)', 'ADJ(D)']
    adjective_list = []
    adverb_pos_list = ['ADV']
    adverb_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        sentences = sent_tokenize(text, 'german')
        for sent in sentences:
            words = word_tokenize(sent, 'german')
            lemmata = tagger.tag_sent(words)
            for lemma in lemmata:
                if lemma[-1] in adjective_pos_list:
                    adjective_list.append(lemma[1])
                elif lemma[-1] in adverb_pos_list:
                    adverb_list.append(lemma[1])
    return Counter(adjective_list), Counter(adverb_list)


def count_abtoenungspartikel(text_list):
    partikel_pos_list = ['ADJ(D)', 'ADV']
    partikel_list = []
    
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        sentences = sent_tokenize(text, 'german')
        for sent in sentences:
            words = word_tokenize(sent, 'german')
            lemmata = tagger.tag_sent(words)
            for lemma in lemmata:
                if lemma[-1] in partikel_pos_list:
                    partikel_list.append(lemma[0])

    abtoenungspartikel_list = [
        'aber', 'auch', 'bloß', 'bloss', 'blos', 'denn', 'doch', 'eben',
        'etwa', 'halt', 'ja', 'mal', 'nur', 'schon', 'vielliecht'
    ]

    abtoenungspartikel = []
    for partikel in partikel_list:
        if partikel in abtoenungspartikel_list:
            abtoenungspartikel.append(partikel)
            
    return Counter(abtoenungspartikel)


def count_interjection(text_list):
    interjection_pos_list = ['ITJ']
    interjection_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        sentences = sent_tokenize(text, 'german')
        for sent in sentences:
            words = word_tokenize(sent, 'german')
            lemmata = tagger.tag_sent(words)
            for lemma in lemmata:
                if lemma[-1] in interjection_pos_list:
                    interjection_list.append(lemma[1])
    return Counter(interjection_list)


def count_interjection2(text_list):
    interjection_list = [
        r'\sheißa\W+|\s', r'\sheissa\W+|\s', r'\sheisa\W+|\s',
        r'\sHeißa\W+|\s', r'\sHeissa\W+|\s', r'\sHeisa\W+|\s',
        r'\shurra\W+|\s', r'\sHurra\W+|\s', r'\sjuchhe\W+|\s', r'\sJuchhe\W+|\s',
        r'\säks\W+|\s', r'\sÄks\W+|\s', r'\spfui\W+|\s', r'\sPfui\W+|\s', r'\spuh\W+|\s', r'\sPuh\W+|\s',
        r'\suh\W+|\s', r'\sUh\W+|\s', r'\shu\W+|\s', r'\sHu\W+|\s', r'\shuhu\W+|\s', r'\sHuhu\W+|\s',
        r'\sau\W+|\s', r'\sAu\W+|\s', r'\sauo\W+|\s', r'\sAuo\W+|\s',
        r'\sweh\W+|\s', r'\sWeh\W+|\s', r'\so\sweh\W+|\s', r'\sO\sweh\W+|\s',
        r'\sätsch\W+|\s', r'\sÄtsch\W+|\s', r'\shoho\W+|\s', r'\sHoho\W+|\s', r'\snanu\W+|\s', r'\sNanu\W+|\s',
        r'\sach\W+|\s', r'\sAch\W+|\s', r'\sah\W+|\s', r'\sAh\W+|\s', r'\shm\W+|\s', r'\sHm\W+|\s',
    ]
    interjection = []
    for i in interjection_list:
        p = re.compile(i)
        for text in text_list:
            result = p.findall(text)
            interjection.extend(result)
    return Counter(interjection)


def count_lemma(tag_text_list):
    lemma_frequency = {}
    for tag_text in tag_text_list:
        for lemma in tag_text:
            if lemma in lemma_frequency.keys():
                lemma_frequency[lemma] += 1
            else:
                lemma_frequency[lemma] = 1
                
    lemma_count = []
    for lemma, freq in lemma_frequency.items():
        lemma_count.append([lemma, freq])
    lemma_count.sort(key=lambda elem: elem[1], reverse=True)

    for lemma, freq in lemma_count[:20]:
        print(lemma + "\t" + str(freq))
        
    return lemma_count


def get_noun(text_list):
    noun_pos_list = ['NN', 'NE']
    tag_text_list = []
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        tokens = word_tokenize(text, 'german')
        noun_list = []
        for token in tokens:
            lemma, pos = tagger.analyze(token)
            if pos in noun_pos_list and len(lemma) > 1:
                noun_list.append(lemma)
        tag_text_list.append(noun_list)
    return count_lemma(tag_text_list)


def get_co_occurrence_adjective_noun(text_list):
    nouns_pos_list = ['NN', 'NE']
    count_dict = {}
    cnt = 0
    for text in text_list:
        cnt += 1
        print(cnt, end='\r')
        lines = sent_tokenize(text, 'german')
        for line in lines:
            sent_list = []
            words = word_tokenize(line)
            lemmata = tagger.tag_sent(words)

            for n, i in enumerate(lemmata[:-1]):
                if lemmata[n][-1] == 'ADJ(A)' and lemmata[n+1][-1] in nouns_pos_list:
                    sent_list.append(lemmata[n][1])
                    sent_list.append(lemmata[n+1][1])

            for i, j in zip(sent_list[0::2], sent_list[1::2]):
                count_dict[i, j] = count_dict.get((i, j), 0) + 1
    co_df = pd.DataFrame.from_dict(count_dict, orient='index')
    co_list=[]
    for i in range(len(co_df)):
        co_list.append([co_df.index[i][0], co_df.index[i][1], co_df[0][i]])
    co_df = pd.DataFrame(co_list, columns=['adjective','noun','freq'])
    co_df = co_df.sort_values(by=['freq'], ascending=False)
    co_df = co_df.reset_index(drop=True)
    return co_df