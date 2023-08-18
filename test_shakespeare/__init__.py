# -*- coding: utf-8 -*-

import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger()

RAW_DATA = os.path.join('shakespeare_data', 'raw')
CLEANED_DATA = os.path.join('shakespeare_data', 'cleaned')
OUTPUT = os.path.join('shakespeare_data', 'word_count.tsv')
