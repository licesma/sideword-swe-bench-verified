---
style: plain
---

## <module> {doc}

 This module houses the GDAL & SRS Exception objects, and the
 check_err() routine which checks the status code returned by
 GDAL/OGR methods.


## GDALException {lead}
\#### GDAL & SRS Exceptions ####

## OGRException {lead}
Legacy name

## OGRIndexError {doc}

    This exception is raised when an invalid index is encountered, and has
    the 'silent_variable_feature' attribute set to true.  This ensures that
    django's templates proceed to use the next lookup type gracefully when
    an Exception is raised.  Fixes ticket #4740.
    

## OGRERR_DICT {lead~1}
\#### GDAL/OGR error checking codes and routine ####

## OGRERR_DICT {lead~2}
OGR Error Codes

## CPLERR_DICT {lead}
CPL Error Codes
http://www.gdal.org/cpl__error_8h.html

## check_err {doc}

    Checks the given CPL/OGRERR, and raises an exception where appropriate.
    
