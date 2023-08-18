# -*- coding: utf-8 -*-

import os
from collections import Counter

from test_shakespeare import CLEANED_DATA, logger


def _process_wc_sentence(sentence):
    return {word.lower().strip() for word in sentence.split(' ') if word.lower().strip() != ''}


def word_count():
    word_counter = Counter()
    for doc in os.listdir(CLEANED_DATA):
        logger.info(f'Word count for {doc}')

        with open(os.path.join(CLEANED_DATA, doc), 'r') as input_stream:
            for line in input_stream:
                for word in _process_wc_sentence(line):
                    word_counter[word] += 1

    return word_counter
