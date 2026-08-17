---
style: plain
---

## <module> {doc}

===================================================================
Determining and plotting the altitude/azimuth of a celestial object
===================================================================

This example demonstrates coordinate transformations and the creation of
visibility curves to assist with observing run planning.

In this example, we make a `~astropy.coordinates.SkyCoord` instance for M33.
The altitude-azimuth coordinates are then found using
`astropy.coordinates.EarthLocation` and `astropy.time.Time` objects.

This example is meant to demonstrate the capabilities of the
`astropy.coordinates` package. For more convenient and/or complex observation
planning, consider the `astroplan <https://astroplan.readthedocs.org/>`_
package.

-------------------

*By: Erik Tollerud, Kelle Cruz*

*License: BSD*

-------------------



## <module>#import:numpy {lead}
\#############################################################################
Let's suppose you are planning to visit picturesque Bear Mountain State Park
in New York, USA. You're bringing your telescope with you (of course), and
someone told you M33 is a great target to observe there. You happen to know
you're free at 11:00 pm local time, and you want to know if it will be up.
Astropy can answer that.

Make print work the same in all versions of Python, set up numpy,
matplotlib, and use a nicer set of plot parameters:

## <module>#import:astropy.units {lead}
\#############################################################################
Import the packages necessary for finding coordinates and making
coordinate transformations

## m33 {lead}
\#############################################################################
`astropy.coordinates.SkyCoord.from_name` uses Simbad to resolve object
names and retrieve coordinates.

Get the coordinates of M33:

## bear_mountain {lead}
\#############################################################################
Use `astropy.coordinates.EarthLocation` to provide the location of Bear
Mountain and set the time to 11pm EDT on 2012 July 12:

## utcoffset {trail}
Eastern Daylight Time

## m33altaz {lead}
\#############################################################################
`astropy.coordinates.EarthLocation.get_site_names` and
`~astropy.coordinates.EarthLocation.get_site_names` can be used to get
locations of major observatories.

Use `astropy.coordinates` to find the Alt, Az coordinates of M33 at as
observed from Bear Mountain at 11pm on 2012 July 12.

## midnight {lead}
\#############################################################################
This is helpful since it turns out M33 is barely above the horizon at this
time. It's more informative to find M33's airmass over the course of
the night.

Find the alt,az coordinates of M33 at 100 times evenly spaced between 10pm
and 7am EDT:

## m33airmasss_July13night {lead}
\#############################################################################
convert alt, az to airmass with `~astropy.coordinates.AltAz.secz` attribute:

## <module>#call:plt.plot~1 {lead}
\#############################################################################
Plot the airmass as a function of time:

## <module>#import:astropy.coordinates~2 {lead}
\#############################################################################
Use  `~astropy.coordinates.get_sun` to find the location of the Sun at 1000
evenly spaced times between noon on July 12 and noon on July 13:

## <module>#import:astropy.coordinates~3 {lead}
\#############################################################################
Do the same with `~astropy.coordinates.get_moon` to find when the moon is
up. Be aware that this will need to download a 10MB file from the internet
to get a precise location of the moon.

## m33altazs_July12_to_13 {lead}
\#############################################################################
Find the alt,az coordinates of M33 at those same times:

## <module>#call:plt.plot~2 {lead}
\#############################################################################
Make a beautiful figure illustrating nighttime and the altitudes of M33 and
the Sun over that time:
