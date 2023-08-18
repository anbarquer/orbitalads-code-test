# -*- coding: utf-8 -*-

from test_shakespeare import OUTPUT, logger


def write_to_output(word_count):
    with open(OUTPUT, 'w+') as output_stream:
        for word, count in word_count.items():
            output_stream.write(f'{word}\t{count}\n')

    logger.info(f'Done. Check output file {OUTPUT}')
