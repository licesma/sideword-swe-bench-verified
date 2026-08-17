---
style: plain
---

## <module>#import:__future__ {lead}
This file is distributed under the same license as the Django package.


## DATE_FORMAT {lead}
The *_FORMAT strings use the Django date format syntax,
see http://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## SHORT_DATETIME_FORMAT {post}
FIRST_DAY_OF_WEEK =

## DATE_INPUT_FORMATS {lead}
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see http://docs.python.org/library/datetime.html#strftime-strptime-behavior
Kept ISO formats as they are in first position

## DATE_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25', '10/25/2006', '10/25/06'

## DATE_INPUT_FORMATS#item:'%Y년 %m월 %d일' {lead}
'%b %d %Y', '%b %d, %Y',            # 'Oct 25 2006', 'Oct 25, 2006'
'%d %b %Y', '%d %b, %Y',            # '25 Oct 2006', '25 Oct, 2006'
'%B %d %Y', '%B %d, %Y',            # 'October 25 2006', 'October 25, 2006'
'%d %B %Y', '%d %B, %Y',            # '25 October 2006', '25 October, 2006'

## DATE_INPUT_FORMATS#item:'%Y년 %m월 %d일' {trail}
'2006년 10월 25일', with localized suffix.

## TIME_INPUT_FORMATS#item:'%H:%M:%S' {trail}
'14:30:59'

## TIME_INPUT_FORMATS#item:'%H:%M:%S.%f' {trail}
'14:30:59.000200'

## TIME_INPUT_FORMATS#item:'%H:%M' {trail}
'14:30'

## TIME_INPUT_FORMATS#item:'%H시 %M분 %S초' {trail}
'14시 30분 59초'

## TIME_INPUT_FORMATS#item:'%H시 %M분' {trail}
'14시 30분'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S' {trail}
'2006-10-25 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M:%S.%f' {trail}
'2006-10-25 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d %H:%M' {trail}
'2006-10-25 14:30'

## DATETIME_INPUT_FORMATS#item:'%Y-%m-%d' {trail}
'2006-10-25'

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

## DATETIME_INPUT_FORMATS#item:'%Y년 %m월 %d일 %H시 %M분 %S초' {trail}
'2006년 10월 25일 14시 30분 59초'

## DATETIME_INPUT_FORMATS#item:'%Y년 %m월 %d일 %H시 %M분' {trail}
'2006년 10월 25일 14시 30분'
