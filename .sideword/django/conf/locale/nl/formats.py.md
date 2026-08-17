---
style: plain
---

## <module>#import:__future__ {lead}
This file is distributed under the same license as the Django package.


## DATE_FORMAT {lead}
The *_FORMAT strings use the Django date format syntax,
see http://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## DATE_FORMAT {trail}
'20 januari 2009'

## TIME_FORMAT {trail}
'15:23'

## DATETIME_FORMAT {trail}
'20 januari 2009 15:23'

## YEAR_MONTH_FORMAT {trail}
'januari 2009'

## MONTH_DAY_FORMAT {trail}
'20 januari'

## SHORT_DATE_FORMAT {trail}
'20-1-2009'

## SHORT_DATETIME_FORMAT {trail}
'20-1-2009 15:23'

## FIRST_DAY_OF_WEEK {trail}
Monday (in Dutch 'maandag')

## DATE_INPUT_FORMATS {lead~1}
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see http://docs.python.org/library/datetime.html#strftime-strptime-behavior

## DATE_INPUT_FORMATS#item:'%d-%m-%Y' {trail}
'20-01-2009', '20-01-09'

## DATE_INPUT_FORMATS#item:'%d/%m/%Y' {trail}
'20/01/2009', '20/01/09'

## DATE_INPUT_FORMATS {lead~2}
'%d %b %Y', '%d %b %y',           # '20 jan 2009', '20 jan 09'
'%d %B %Y', '%d %B %y',           # '20 januari 2009', '20 januari 09'

## TIME_INPUT_FORMATS {lead}
Kept ISO formats as one is in first position

## TIME_INPUT_FORMATS#item:'%H:%M:%S' {trail}
'15:23:35'

## TIME_INPUT_FORMATS#item:'%H:%M:%S.%f' {trail}
'15:23:35.000200'

## TIME_INPUT_FORMATS#item:'%H.%M:%S' {trail}
'15.23:35'

## TIME_INPUT_FORMATS#item:'%H.%M:%S.%f' {trail}
'15.23:35.000200'

## TIME_INPUT_FORMATS#item:'%H.%M' {trail}
'15.23'

## TIME_INPUT_FORMATS#item:'%H:%M' {trail}
'15:23'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H:%M:%S' {lead}
With time in %H:%M:%S :

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H:%M:%S' {lead}
'20-01-2009 15:23:35', '20-01-09 15:23:35', '2009-01-20 15:23:35'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H:%M:%S.%f' {lead}
'20/01/2009 15:23:35', '20/01/09 15:23:35', '2009/01/20 15:23:35'
'%d %b %Y %H:%M:%S', '%d %b %y %H:%M:%S',   # '20 jan 2009 15:23:35', '20 jan 09 15:23:35'
'%d %B %Y %H:%M:%S', '%d %B %y %H:%M:%S',   # '20 januari 2009 15:23:35', '20 januari 2009 15:23:35'
With time in %H:%M:%S.%f :

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H:%M:%S.%f' {lead}
'20-01-2009 15:23:35.000200', '20-01-09 15:23:35.000200', '2009-01-20 15:23:35.000200'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H.%M:%S' {lead}
'20/01/2009 15:23:35.000200', '20/01/09 15:23:35.000200', '2009/01/20 15:23:35.000200'
With time in %H.%M:%S :

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H.%M:%S' {trail}
'20-01-2009 15.23:35', '20-01-09 15.23:35'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H.%M:%S' {trail}
'20/01/2009 15.23:35', '20/01/09 15.23:35'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H.%M:%S.%f' {lead}
'%d %b %Y %H.%M:%S', '%d %b %y %H.%M:%S',   # '20 jan 2009 15.23:35', '20 jan 09 15.23:35'
'%d %B %Y %H.%M:%S', '%d %B %y %H.%M:%S',   # '20 januari 2009 15.23:35', '20 januari 2009 15.23:35'
With time in %H.%M:%S.%f :

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H.%M:%S.%f' {trail}
'20-01-2009 15.23:35.000200', '20-01-09 15.23:35.000200'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H.%M:%S.%f' {trail}
'20/01/2009 15.23:35.000200', '20/01/09 15.23:35.000200'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H:%M' {lead}
With time in %H:%M :

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H:%M' {trail}
'20-01-2009 15:23', '20-01-09 15:23', '2009-01-20 15:23'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H:%M' {trail}
'20/01/2009 15:23', '20/01/09 15:23', '2009/01/20 15:23'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H.%M' {lead}
'%d %b %Y %H:%M', '%d %b %y %H:%M',         # '20 jan 2009 15:23', '20 jan 09 15:23'
'%d %B %Y %H:%M', '%d %B %y %H:%M',         # '20 januari 2009 15:23', '20 januari 2009 15:23'
With time in %H.%M :

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y %H.%M' {trail}
'20-01-2009 15.23', '20-01-09 15.23'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y %H.%M' {trail}
'20/01/2009 15.23', '20/01/09 15.23'

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y' {lead}
'%d %b %Y %H.%M', '%d %b %y %H.%M',         # '20 jan 2009 15.23', '20 jan 09 15.23'
'%d %B %Y %H.%M', '%d %B %y %H.%M',         # '20 januari 2009 15.23', '20 januari 2009 15.23'
Without time :

## DATETIME_INPUT_FORMATS#item:'%d-%m-%Y' {trail}
'20-01-2009', '20-01-09', '2009-01-20'

## DATETIME_INPUT_FORMATS#item:'%d/%m/%Y' {trail}
'20/01/2009', '20/01/09', '2009/01/20'

## DATETIME_INPUT_FORMATS {lead}
'%d %b %Y', '%d %b %y',                     # '20 jan 2009', '20 jan 09'
'%d %B %Y', '%d %B %y',                     # '20 januari 2009', '20 januari 2009'
