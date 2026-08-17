
import sys
import argparse

import numpy as np

from astropy.io import fits
from astropy import log, __version__


DESCRIPTION = """
Print the header(s) of a FITS file. Optional arguments allow the desired
extension(s), keyword(s), and output format to be specified.
Note that in the case of a compressed image, the decompressed header is
shown by default.

This script is part of the Astropy package. See
https://docs.astropy.org/en/latest/io/fits/usage/scripts.html#module-astropy.io.fits.scripts.fitsheader
for further documentation.
""".strip()


class ExtensionNotFoundException(Exception):
    pass


class HeaderFormatter:

    def __init__(self, filename, verbose=True):
        self.filename = filename
        self.verbose = verbose
        self._hdulist = fits.open(filename)

    def parse(self, extensions=None, keywords=None, compressed=False):
        if extensions is None:
            hdukeys = range(len(self._hdulist))
        else:
            hdukeys = []
            for ext in extensions:
                try:
                    hdukeys.append(int(ext))
                except ValueError:
                    parts = ext.split(',')
                    if len(parts) > 1:
                        extname = ','.join(parts[0:-1])
                        extver = int(parts[-1])
                        hdukeys.append((extname, extver))
                    else:
                        hdukeys.append(ext)

        return self._parse_internal(hdukeys, keywords, compressed)

    def _parse_internal(self, hdukeys, keywords, compressed):
        result = []
        for idx, hdu in enumerate(hdukeys):
            try:
                cards = self._get_cards(hdu, keywords, compressed)
            except ExtensionNotFoundException:
                continue

            if idx > 0:
                result.append('\n')
            result.append(f'# HDU {hdu} in {self.filename}:\n')
            for c in cards:
                result.append(f'{c}\n')
        return ''.join(result)

    def _get_cards(self, hdukey, keywords, compressed):
        try:
            if compressed:
                header = self._hdulist[hdukey]._header
            else:
                header = self._hdulist[hdukey].header
        except (IndexError, KeyError):
            message = f'{self.filename}: Extension {hdukey} not found.'
            if self.verbose:
                log.warning(message)
            raise ExtensionNotFoundException(message)

        if not keywords:
            cards = header.cards
        else:
            cards = []
            for kw in keywords:
                try:
                    crd = header.cards[kw]
                    if isinstance(crd, fits.card.Card):
                        cards.append(crd)
                    else:
                        cards.extend(crd)
                except KeyError:
                    if self.verbose:
                        log.warning('{filename} (HDU {hdukey}): '
                                    'Keyword {kw} not found.'.format(
                                        filename=self.filename,
                                        hdukey=hdukey,
                                        kw=kw))
        return cards

    def close(self):
        self._hdulist.close()


class TableHeaderFormatter(HeaderFormatter):

    def _parse_internal(self, hdukeys, keywords, compressed):
        tablerows = []
        for hdu in hdukeys:
            try:
                for card in self._get_cards(hdu, keywords, compressed):
                    tablerows.append({'filename': self.filename,
                                      'hdu': hdu,
                                      'keyword': card.keyword,
                                      'value': str(card.value)})
            except ExtensionNotFoundException:
                pass

        if tablerows:
            from astropy import table
            return table.Table(tablerows)
        return None


def print_headers_traditional(args):
    for idx, filename in enumerate(args.filename):
        if idx > 0 and not args.keyword:
            print()

        formatter = None
        try:
            formatter = HeaderFormatter(filename)
            print(formatter.parse(args.extensions,
                                  args.keyword,
                                  args.compressed), end='')
        except OSError as e:
            log.error(str(e))
        finally:
            if formatter:
                formatter.close()


def print_headers_as_table(args):
    tables = []
    for filename in args.filename:
        formatter = None
        try:
            formatter = TableHeaderFormatter(filename)
            tbl = formatter.parse(args.extensions,
                                  args.keyword,
                                  args.compressed)
            if tbl:
                tables.append(tbl)
        except OSError as e:
            log.error(str(e))
        finally:
            if formatter:
                formatter.close()

    if len(tables) == 0:
        return False
    elif len(tables) == 1:
        resulting_table = tables[0]
    else:
        from astropy import table
        resulting_table = table.vstack(tables)
    resulting_table.write(sys.stdout, format=args.table)


def print_headers_as_comparison(args):
    from astropy import table
    tables = []
    for filename in args.filename:
        formatter = None
        try:
            formatter = TableHeaderFormatter(filename, verbose=False)
            tbl = formatter.parse(args.extensions,
                                  args.keyword,
                                  args.compressed)
            if tbl:
                tbl = tbl[np.where(tbl['keyword'] != '')]
            else:
                tbl = table.Table([[filename]], names=('filename',))
            tables.append(tbl)
        except OSError as e:
            log.error(str(e))
        finally:
            if formatter:
                formatter.close()

    if len(tables) == 0:
        return False
    elif len(tables) == 1:
        resulting_table = tables[0]
    else:
        resulting_table = table.vstack(tables)

    hdus = resulting_table['hdu']
    if np.ma.isMaskedArray(hdus):
        hdus = hdus.compressed()
    if len(np.unique(hdus)) > 1:
        for tab in tables:
            new_column = table.Column(
                [f"{row['hdu']}:{row['keyword']}" for row in tab])
            tab.add_column(new_column, name='hdu+keyword')
        keyword_column_name = 'hdu+keyword'
    else:
        keyword_column_name = 'keyword'

    final_tables = []
    for tab in tables:
        final_table = [table.Column([tab['filename'][0]], name='filename')]
        if 'value' in tab.colnames:
            for row in tab:
                if row['keyword'] in ('COMMENT', 'HISTORY'):
                    continue
                final_table.append(table.Column([row['value']],
                                                name=row[keyword_column_name]))
        final_tables.append(table.Table(final_table))
    final_table = table.vstack(final_tables)
    if args.sort:
        final_table.sort(args.sort)
    final_table.pprint(max_lines=-1, max_width=-1)


def main(args=None):

    parser = argparse.ArgumentParser(
        description=DESCRIPTION,
        formatter_class=argparse.RawDescriptionHelpFormatter)

    parser.add_argument(
        '--version', action='version',
        version=f'%(prog)s {__version__}')

    parser.add_argument('-e', '--extension', metavar='HDU',
                        action='append', dest='extensions',
                        help='specify the extension by name or number; '
                             'this argument can be repeated '
                             'to select multiple extensions')
    parser.add_argument('-k', '--keyword', metavar='KEYWORD',
                        action='append', type=str,
                        help='specify a keyword; this argument can be '
                             'repeated to select multiple keywords; '
                             'also supports wildcards')
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument('-t', '--table',
                            nargs='?', default=False, metavar='FORMAT',
                            help='print the header(s) in machine-readable table '
                                 'format; the default format is '
                                 '"ascii.fixed_width" (can be "ascii.csv", '
                                 '"ascii.html", "ascii.latex", "fits", etc)')
    mode_group.add_argument('-f', '--fitsort', action='store_true',
                            help='print the headers as a table with each unique '
                                 'keyword in a given column (fitsort format) ')
    parser.add_argument('-s', '--sort', metavar='SORT_KEYWORD',
                        action='append', type=str,
                        help='sort output by the specified header keywords, '
                             'can be repeated to sort by multiple keywords; '
                             'Only supported with -f/--fitsort')
    parser.add_argument('-c', '--compressed', action='store_true',
                        help='for compressed image data, '
                             'show the true header which describes '
                             'the compression rather than the data')
    parser.add_argument('filename', nargs='+',
                        help='path to one or more files; '
                             'wildcards are supported')
    args = parser.parse_args(args)

    if args.table is None:
        args.table = 'ascii.fixed_width'

    if args.sort:
        args.sort = [key.replace('.', ' ') for key in args.sort]
        if not args.fitsort:
            log.error('Sorting with -s/--sort is only supported in conjunction with -f/--fitsort')
            sys.exit(2)

    if args.keyword:
        args.keyword = [key.replace('.', ' ') for key in args.keyword]

    try:
        if args.table:
            print_headers_as_table(args)
        elif args.fitsort:
            print_headers_as_comparison(args)
        else:
            print_headers_traditional(args)
    except OSError:
        pass
