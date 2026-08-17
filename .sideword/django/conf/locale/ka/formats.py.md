---
style: plain
---

## <module>#import:__future__ {lead}
This file is distributed under the same license as the Django package.


## DATE_FORMAT {lead}
The *_FORMAT strings use the Django date format syntax,
see http://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## FIRST_DAY_OF_WEEK {trail}
(Monday)

## DATE_INPUT_FORMATS {lead~1}
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see http://docs.python.org/library/datetime.html#strftime-strptime-behavior
Kept ISO formats as they are in first position

## DATE_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25', '10/25/2006', '10/25/06'

## DATE_INPUT_FORMATS {lead~2}
'%d %b %Y', '%d %b, %Y', '%d %b. %Y',   # '25 Oct 2006', '25 Oct, 2006', '25 Oct. 2006'
'%d %B %Y', '%d %B, %Y',                # '25 October 2006', '25 October, 2006'
'%d.%m.%Y', '%d.%m.%y',                 # '25.10.2006', '25.10.06'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S' {trail}
'2006-10-25 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S.%f' {trail}
'2006-10-25 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M' {trail}
'2006-10-25 14:30'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M:%S' {trail}
'25.10.2006 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M:%S.%f' {trail}
'25.10.2006 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M' {trail}
'25.10.2006 14:30'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y' {trail}
'25.10.2006'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%y %H:%M:%S' {trail}
'25.10.06 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%y %H:%M:%S.%f' {trail}
'25.10.06 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%y %H:%M' {trail}
'25.10.06 14:30'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%y' {trail}
'25.10.06'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M:%S' {trail}
'10/25/2006 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M:%S.%f' {trail}
'10/25/2006 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y %H:%M' {trail}
'10/25/2006 14:30'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%Y' {trail}
'10/25/2006'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M:%S' {trail}
'10/25/06 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M:%S.%f' {trail}
'10/25/06 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y %H:%M' {trail}
'10/25/06 14:30'

## DATETIME_INPUT_FORMATS#item:'%m/%d/%y' {trail}
'10/25/06'
