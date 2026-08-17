# -*- encoding: utf-8 -*-
from __future__ import unicode_literals

DATE_FORMAT = 'Y. F j.'
TIME_FORMAT = 'G.i'
DATETIME_FORMAT = 'Y. F j. G.i'
YEAR_MONTH_FORMAT = 'Y. F'
MONTH_DAY_FORMAT = 'F j.'
SHORT_DATE_FORMAT = 'Y.m.d.'
SHORT_DATETIME_FORMAT = 'Y.m.d. G.i'
FIRST_DAY_OF_WEEK = 1

DATE_INPUT_FORMATS = [
    '%Y.%m.%d.',
]
TIME_INPUT_FORMATS = [
    '%H.%M.%S',
    '%H.%M',
]
DATETIME_INPUT_FORMATS = [
    '%Y.%m.%d. %H.%M.%S',
    '%Y.%m.%d. %H.%M.%S.%f',
    '%Y.%m.%d. %H.%M',
    '%Y.%m.%d.',
]
DECIMAL_SEPARATOR = ','
THOUSAND_SEPARATOR = ' '
NUMBER_GROUPING = 3
