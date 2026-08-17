---
style: plain
---

## <module> {lead}
This file is distributed under the same license as the Django package.


## <module>#import:__future__ {lead}
The *_FORMAT strings use the Django date format syntax,
see http://docs.djangoproject.com/en/dev/ref/templates/builtins/#date

## FIRST_DAY_OF_WEEK {trail}
Monday

## DATE_INPUT_FORMATS {lead~1}
The *_INPUT_FORMATS strings use the Python strftime format syntax,
see http://docs.python.org/library/datetime.html#strftime-strptime-behavior

## DATE_INPUT_FORMATS#item:'%d.%m.%Y' {trail}
'25.10.2006', '25.10.06'

## DATE_INPUT_FORMATS {lead~2}
'%d. %B %Y', '%d. %b. %Y',  # '25. October 2006', '25. Oct. 2006'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M:%S' {trail}
'25.10.2006 14:30:59'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M:%S.%f' {trail}
'25.10.2006 14:30:59.000200'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y %H:%M' {trail}
'25.10.2006 14:30'

## DATETIME_INPUT_FORMATS#item:'%d.%m.%Y' {trail}
'25.10.2006'

## DECIMAL_SEPARATOR {lead}
these are the separators for non-monetary numbers. For monetary numbers,
the DECIMAL_SEPARATOR is a . (decimal point) and the THOUSAND_SEPARATOR is a
' (single quote).
For details, please refer to http://www.bk.admin.ch/dokumentation/sprachen/04915/05016/index.html?lang=de
(in German) and the documentation

## THOUSAND_SEPARATOR {trail}
non-breaking space
