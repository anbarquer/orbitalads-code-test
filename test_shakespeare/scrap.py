# -*- coding: utf-8 -*-

import os
from pathlib import Path

import requests

from test_shakespeare import RAW_DATA
from test_shakespeare import logger

DOCUMENTS = [
    'https://storage.googleapis.com/apache-beam-samples/shakespeare/kinglear.txt',
    'https://storage.googleapis.com/apache-beam-samples/shakespeare/othello.txt',
    'https://storage.googleapis.com/apache-beam-samples/shakespeare/romeoandjuliet.txt']


def _download_file(url):
    Path(RAW_DATA).mkdir(parents=True, exist_ok=True)
    local_filename = os.path.join(RAW_DATA, os.path.basename(url))

    try:
        response = requests.get(url)
        logger.info(f'GET - {url}\t\tSTATUS - {response.status_code}')

        with open(local_filename, 'w+') as local_file_stream:
            local_file_stream.write(response.text)
    except Exception as err:
        logger.error(err)


def download_data():
    for doc in DOCUMENTS:
        _download_file(doc)
    logger.info(f'You can check all the downloaded data in {RAW_DATA}')
