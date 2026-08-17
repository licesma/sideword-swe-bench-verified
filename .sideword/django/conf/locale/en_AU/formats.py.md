---
style: plain
---

## <module>#import:__future__ {lead}
This file is distributed under the same license as the Django package.


## DATE_FORMAT {lead}
The *_FORMAT strings use the Django date format syntax,
see http://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## DATE_FORMAT {trail}
'25 Oct 2006'

## TIME_FORMAT {trail}
'2:30 p.m.'

## DATETIME_FORMAT {trail}
'25 Oct 2006, 2:30 p.m.'

## YEAR_MONTH_FORMAT {trail}
'October 2006'

## MONTH_DAY_FORMAT {trail}
'25 October'

## SHORT_DATE_FORMAT {trail}
'25/10/2006'

## SHORT_DATETIME_FORMAT {trail}
'25/10/2006 2:30 p.m.'

## FIRST_DAY_OF_WEEK {trail}
Sunday

## DATE_INPUT_FORMATS {lead~1}
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see http://docs.python.org/library/datetime.html#strftime-strptime-behavior

## DATE_INPUT_FORMATS#item:'%d/%m/%Y' {trail}
'25/10/2006', '25/10/06'

## DATE_INPUT_FORMATS {lead~2}
'%b %d %Y', '%b %d, %Y',          # 'Oct 25 2006', 'Oct 25, 2006'
'%d %b %Y', '%d %b, %Y',          # '25 Oct 2006', '25 Oct, 2006'
'%B %d %Y', '%B %d, %Y',          # 'October 25 2006', 'October 25, 2006'
'%d %B %Y', '%d %B, %Y',          # '25 October 2006', '25 October, 2006'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S' {trail}
'2006-10-25 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S.%f' {trail}
'2006-10-25 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M' {trail}
'2006-10-25 14:30'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H:%M:%S' {trail}
'25/10/2006 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H:%M:%S.%f' {trail}
'25/10/2006 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H:%M' {trail}
'25/10/2006 14:30'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y' {trail}
'25/10/2006'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%y %H:%M:%S' {trail}
'25/10/06 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%y %H:%M:%S.%f' {trail}
'25/10/06 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%y %H:%M' {trail}
'25/10/06 14:30'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%y' {trail}
'25/10/06'
