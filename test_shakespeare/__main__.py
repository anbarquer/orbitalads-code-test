# -*- coding: utf-8 -*-

import sys

import click

from test_shakespeare.clean import clean_data
from test_shakespeare.linguistics import word_count
from test_shakespeare.output import write_to_output
from test_shakespeare.scrap import download_data


@click.command()
@click.option('--download',
              required=False,
              is_flag=True,
              help='Download data')
@click.option('--wc',
              required=False,
              is_flag=True,
              help='Get word count for all the data')
def main(download=None, wc=None):
    """ Text word count """

    if download:
        download_data()
        clean_data()

    if wc:
        words = word_count()
        write_to_output(words)


if __name__ == '__main__':
    sys.exit(main())  # pragma: no cover
