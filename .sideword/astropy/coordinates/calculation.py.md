---
style: numpy
---

## <module> {lead}
Licensed under a 3-clause BSD style license - see LICENSE.rst

## <module>#import:re {lead}
Standard library

## <module>#import:astropy {lead}
Third-party

## get_sign {doc}

    

## _CONST_TO_SIGNS {lead}
Some of the constellation names map to different astrological "sign names".
Astrologers really needs to talk to the IAU...

## _get_zodiac {lead}
https://stackoverflow.com/questions/12791871/chinese-zodiac-python-program

## horoscope {doc}

    Enter your birthday as an `astropy.time.Time` object and
    receive a mystical horoscope about things to come.

    Parameters
    ----------
    birthday : `astropy.time.Time` or str
        Your birthday as a `datetime.datetime` or `astropy.time.Time` object
        or "YYYY-MM-DD"string.
    corrected : bool
        Whether to account for the precession of the Earth instead of using the
        ancient Greek dates for the signs.  After all, you do want your *real*
        horoscope, not a cheap inaccurate approximation, right?

    chinese : bool
        Chinese annual zodiac wisdom instead of Western one.

    Returns
    -------
    Infinite wisdom, condensed into astrologically precise prose.

    Notes
    -----
    This function was implemented on April 1.  Take note of that date.
    

## horoscope#if:chinese/assign:zodiac_sign {lead}
TODO: Make this more accurate by using the actual date, not just year
Might need third-party tool like https://pypi.org/project/lunardate

## horoscope#if:chinese/try/with:urlopen(res)/try/assign:item {lead}
TODO: Also include Love, Family & Friends, Work, Money, More?

## horoscope#if:chinese/else/if:corrected/with:warnings.catch_warnings()/call:warnings.simplefilter/arg:'ignore' {trail}
Ignore ErfaWarning
