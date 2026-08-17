---
style: plain
---

## <module> {lead}
This file is distributed under the same license as the Django package.

The *_FORMAT strings use the Django date format syntax,
see https://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## DATE_FORMAT {lead}
Formatting for date objects.

## TIME_FORMAT {lead}
Formatting for time objects.

## DATETIME_FORMAT {lead}
Formatting for datetime objects.

## YEAR_MONTH_FORMAT {lead}
Formatting for date objects when only the year and month are relevant.

## MONTH_DAY_FORMAT {lead}
Formatting for date objects when only the month and day are relevant.

## SHORT_DATE_FORMAT {lead}
Short formatting for date objects.

## SHORT_DATETIME_FORMAT {lead}
Short formatting for datetime objects.

## FIRST_DAY_OF_WEEK {lead}
First day of week, to be used on calendars.
0 means Sunday, 1 means Monday...

## DATE_INPUT_FORMATS {lead}
Formats to be used when parsing dates from input boxes, in order.
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see https://docs.python.org/library/datetime.html#strftime-strptime-behavior
Note that these format strings are different from the ones to display dates.
Kept ISO formats as they are in first position

## DATE_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25', '10/25/2006', '10/25/06'

## DATE_INPUT_FORMATS#item:'%b %d %Y' {trail}
'Oct 25 2006', 'Oct 25, 2006'

## DATE_INPUT_FORMATS#item:'%d %b %Y' {trail}
'25 Oct 2006', '25 Oct, 2006'

## DATE_INPUT_FORMATS#item:'%B %d %Y' {trail}
'October 25 2006', 'October 25, 2006'

## DATE_INPUT_FORMATS#item:'%d %B %Y' {trail}
'25 October 2006', '25 October, 2006'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S' {trail}
'2006-10-25 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S.%f' {trail}
'2006-10-25 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M' {trail}
'2006-10-25 14:30'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M:%S' {trail}
'10/25/2006 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M:%S.%f' {trail}
'10/25/2006 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M' {trail}
'10/25/2006 14:30'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M:%S' {trail}
'10/25/06 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M:%S.%f' {trail}
'10/25/06 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M' {trail}
'10/25/06 14:30'

## TIME_INPUT_FORMATS#item:'%H:%M:%S' {trail}
'14:30:59'

## TIME_INPUT_FORMATS#item:'%H:%M:%S.%f' {trail}
'14:30:59.000200'

## TIME_INPUT_FORMATS#item:'%H:%M' {trail}
'14:30'

## DECIMAL_SEPARATOR {lead}
Decimal separator symbol.

## THOUSAND_SEPARATOR {lead}
Thousand separator symbol.

## NUMBER_GROUPING {lead}
Number of digits that will be together, when splitting them by
THOUSAND_SEPARATOR. 0 means no grouping, 3 means splitting by thousands.
