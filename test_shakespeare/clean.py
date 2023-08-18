# -*- coding: utf-8 -*-

import os
import re
import string
from pathlib import Path

from test_shakespeare import RAW_DATA, CLEANED_DATA, logger

REPLACE_CHARS = [
    ('\t', ' ')
]
SUB_REGEX = [
    re.compile(r'^\s+$|\n')
]


def _replace_chars(sentence):
    for char, repl in REPLACE_CHARS:
        sentence = sentence.replace(char, repl)
    return sentence


def _sub_regex(sentence):
    for regex in SUB_REGEX:
        sentence = re.sub(regex, '', sentence)
    return sentence


def _remove_punctuation(sentence):
    return ''.join([c for c in sentence if c not in string.punctuation])


def _trim_whitespaces(sentence):
    return sentence.strip()


def _clean_sentence(input_stream):
    for sentence in input_stream:
        sentence = _replace_chars(sentence)
        sentence = _sub_regex(sentence)
        sentence = _remove_punctuation(sentence)
        sentence = _trim_whitespaces(sentence)

        if sentence:
            yield sentence


def clean_data():
    Path(CLEANED_DATA).mkdir(parents=True, exist_ok=True)

    for doc in os.listdir(RAW_DATA):
        logger.info(f'Cleaning {doc}')
        with open(os.path.join(RAW_DATA, doc), 'r') as input_stream, \
                open(os.path.join(CLEANED_DATA, f'{doc}'), 'w+') as output_stream:
            for line in _clean_sentence(input_stream):
                output_stream.write(f'{line}\n')

    logger.info(f'You can check all the cleaned data in {CLEANED_DATA}')
