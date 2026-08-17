---
style: plain
---

## <module>#import:__future__ {lead}
This file is distributed under the same license as the Django package.


## DATE_FORMAT {lead}
The *_FORMAT strings use the Django date format syntax,
see http://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## FIRST_DAY_OF_WEEK {trail}
Monday

## DATE_INPUT_FORMATS {lead~1}
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see http://docs.python.org/library/datetime.html#strftime-strptime-behavior

## DATE_INPUT_FORMATS#item:'%d.%m.%Y'~1 {trail}
'05.01.2006', '05.01.06'

## DATE_INPUT_FORMATS#item:'%d. %m. %Y'~2 {trail}
'5. 1. 2006', '5. 1. 06'

## DATE_INPUT_FORMATS {lead~2}
'%d. %B %Y', '%d. %b. %Y',  # '25. October 2006', '25. Oct. 2006'

## TIME_INPUT_FORMATS {lead}
Kept ISO formats as one is in first position

## TIME_INPUT_FORMATS#item:'%H:%M:%S' {trail}
'04:30:59'

## TIME_INPUT_FORMATS#item:'%H.%M' {trail}
'04.30'

## TIME_INPUT_FORMATS#item:'%H:%M' {trail}
'04:30'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M:%S'~1 {trail}
'05.01.2006 04:30:59'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M:%S.%f'~1 {trail}
'05.01.2006 04:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H.%M'~1 {trail}
'05.01.2006 04.30'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M'~1 {trail}
'05.01.2006 04:30'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y'~1 {trail}
'05.01.2006'

## DATETIME_INPUT_FORMATS#item:'%d. %m. %Y %H:%M:%S'~2 {trail}
'05. 01. 2006 04:30:59'

## DATETIME_INPUT_FORMATS#item:'%d. %m. %Y %H:%M:%S.%f'~2 {trail}
'05. 01. 2006 04:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d. %m. %Y %H.%M'~2 {trail}
'05. 01. 2006 04.30'

## DATETIME_INPUT_FORMATS#item:'%d. %m. %Y %H:%M'~2 {trail}
'05. 01. 2006 04:30'

## DATETIME_INPUT_FORMATS#item:'%d. %m. %Y'~2 {trail}
'05. 01. 2006'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H.%M' {trail}
'2006-01-05 04.30'

## THOUSAND_SEPARATOR {trail}
non-breaking space
