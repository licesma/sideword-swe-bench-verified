---
style: numpy
---

## <module> {doc}

A module for finding, managing, and using fonts across platforms.

This module provides a single :class:`FontManager` instance that can
be shared across backends and platforms.  The :func:`findfont`
function returns the best TrueType (TTF) font file in the local or
system font path that matches the specified :class:`FontProperties`
instance.  The :class:`FontManager` also handles Adobe Font Metrics
(AFM) font files for use by the PostScript backend.

The design is based on the `W3C Cascading Style Sheet, Level 1 (CSS1)
font specification <http://www.w3.org/TR/1998/REC-CSS2-19980512/>`_.
Future versions may implement the Level 2 or 2.1 specifications.


## <module>#import:functools {lead}
KNOWN ISSUES

  - documentation
  - font variant is untested
  - font stretch is incomplete
  - font size is incomplete
  - default font algorithm needs improvement and testing
  - setWeights function needs improvement
  - 'light' is an invalid weight value, remove it.

## MSFolders {lead}
 OS Font paths

## X11FontDirectories#item:"/usr/X11R6/lib/X11/fonts/TTF/" {lead}
an old standard installation point

## X11FontDirectories#item:"/usr/share/fonts/" {lead}
here is the new standard location for fonts

## X11FontDirectories#item:"/usr/local/share/fonts/" {lead}
documented as a good place to install new fonts

## X11FontDirectories#item:"/usr/lib/openoffice/share/fonts/truetype/" {lead}
common application, not really useful

## X11FontDirectories#item:str(Path(os.environ.get('XDG_DATA_HOME', Path.home() / ".local/share")) / "fonts") {lead}
user fonts

## OSXFontDirectories#item:"/opt/local/share/fonts" {lead}
fonts installed via MacPorts

## OSXFontDirectories#item:str(Path.home() / "Library/Fonts") {lead}
user fonts

## get_fontext_synonyms {doc}

    Return a list of file extensions extensions that are synonyms for
    the given file extension *fileext*.
    

## list_fonts {doc}

    Return a list of all fonts matching any of the extensions, found
    recursively under the directory.
    

## list_fonts#return {lead}
os.walk ignores access errors, unlike Path.glob.

## win32FontDirectory {doc}

    Return the user-specified font directory for Win32.  This is
    looked up from the registry key::

      \\HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders\Fonts

    If the key is not found, ``%WINDIR%\Fonts`` will be returned.
    

## _win32RegistryFonts {doc}

    Searches for fonts in the Windows registry.

    Parameters
    ----------
    reg_domain : int
        The top level registry domain (e.g. HKEY_LOCAL_MACHINE).

    base_dir : str
        The path to the folder where the font files are usually located (e.g.
        C:\Windows\Fonts). If only the filename of the font is stored in the
        registry, the absolute path is built relative to this base directory.

    Returns
    -------
    `set`
        `pathlib.Path` objects with the absolute path to the font files found.

    

## _win32RegistryFonts#for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(reg_domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/assign:key, value, tp {lead}
value may contain the filename of the font or its
absolute path.

## _win32RegistryFonts#for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(reg_domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/assign:value {lead}
Work around for https://bugs.python.org/issue25778, which
is fixed in Py>=3.6.1.

## _win32RegistryFonts#for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(reg_domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/try/assign:path {lead}
If value contains already an absolute path, then it
is not changed further.

## _win32RegistryFonts#for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(reg_domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/try/except:RuntimeError/continue {lead}
Don't fail with invalid entries.

## win32InstalledFonts {doc}

    Search for fonts in the specified font directory, or use the
    system directories if none given. Additionally, it is searched for user
    fonts installed. A list of TrueType font filenames are returned by default,
    or AFM fonts if *fontext* == 'afm'.
    

## win32InstalledFonts#call:items.update {lead}
System fonts

## win32InstalledFonts#for:userdir in MSUserFontDirectories {lead}
User fonts

## win32InstalledFonts#return {lead}
Keep only paths with matching file extension.

## OSXInstalledFonts {doc}
Get list of font files on OS X.

## _call_fc_list {doc}
Cache and list the font filenames known to `fc-list`.
    

## _call_fc_list#assign:timer {lead}
Delay the warning by 5s.

## get_fontconfig_fonts {doc}
List the font filenames known to `fc-list` having the given extension.
    

## findSystemFonts {doc}

    Search for fonts in the specified font paths.  If no paths are
    given, will use a standard set of system paths, as well as the
    list of fonts tracked by fontconfig if fontconfig is installed and
    available.  A list of TrueType fonts are returned by default with
    AFM fonts as an option.
    

## findSystemFonts#if:fontpaths is None/if:sys.platform == 'win32'/call:fontfiles.update {lead}
now get all installed fonts directly...

## FontEntry {doc}

    A class for storing Font properties.  It is used when populating
    the font lookup dictionary.
    

## ttfFontProperty {doc}

    Extract information from a TrueType font file.

    Parameters
    ----------
    font : `.FT2Font`
        The TrueType font file from which information will be extracted.

    Returns
    -------
    `FontEntry`
        The extracted font properties.

    

## ttfFontProperty#assign:sfnt {lead}
 Styles are: italic, oblique, and normal (default)

## ttfFontProperty#assign:sfnt2 {lead}
These tables are actually mac_roman-encoded, but mac_roman support may be
missing in some alternative Python implementations and we are only going
to look for ASCII substrings, where any ASCII-compatible encoding works
- or big-endian UTF-16, since important Microsoft fonts use that.

## ttfFontProperty#if:name.lower() in ['capitals', 'small-caps'] {lead~1}
 Variants are: small-caps and normal (default)

## ttfFontProperty#if:name.lower() in ['capitals', 'small-caps'] {lead~2}
 !!!!  Untested

## ttfFontProperty#if:sfnt4.find('narrow') >= 0 or sfnt4.find('condensed') >= 0 or sfnt4.find('cond') >= 0 {lead}
 Stretch can be absolute and relative
 Absolute stretches are: ultra-condensed, extra-condensed, condensed,
   semi-condensed, normal, semi-expanded, expanded, extra-expanded,
   and ultra-expanded.
 Relative stretches are: wider, narrower
 Child value is: inherit

## ttfFontProperty#if:not font.scalable {lead}
 Sizes can be absolute and relative.
 Absolute sizes are: xx-small, x-small, small, medium, large, x-large,
   and xx-large.
 Relative sizes are: larger, smaller
 Length value is an absolute font size, e.g., 12pt
 Percentage values are in 'em's.  Most robust specification.

## afmFontProperty {doc}

    Extract information from an AFM font file.

    Parameters
    ----------
    font : `.AFM`
        The AFM font file from which information will be extracted.

    Returns
    -------
    `FontEntry`
        The extracted font properties.
    

## afmFontProperty#if:font.get_angle() != 0 or 'italic' in name.lower() {lead}
 Styles are: italic, oblique, and normal (default)

## afmFontProperty#if:name.lower() in ['capitals', 'small-caps'] {lead~1}
 Variants are: small-caps and normal (default)

## afmFontProperty#if:name.lower() in ['capitals', 'small-caps'] {lead~2}
!!!!  Untested

## afmFontProperty#if:'demi cond' in fontname {lead}
 Stretch can be absolute and relative
 Absolute stretches are: ultra-condensed, extra-condensed, condensed,
   semi-condensed, normal, semi-expanded, expanded, extra-expanded,
   and ultra-expanded.
 Relative stretches are: wider, narrower
 Child value is: inherit

## afmFontProperty#assign:size {lead~1}
 Sizes can be absolute and relative.
 Absolute sizes are: xx-small, x-small, small, medium, large, x-large,
   and xx-large.
 Relative sizes are: larger, smaller
 Length value is an absolute font size, e.g., 12pt
 Percentage values are in 'em's.  Most robust specification.

## afmFontProperty#assign:size {lead~2}
 All AFM fonts are apparently scalable.

## createFontList {doc}

    A function to create a font lookup list.  The default is to create
    a list of TrueType fonts.  An AFM font list can optionally be
    created.
    

## createFontList#assign:seen {lead}
 Add fonts from list of known font files.

## FontProperties {doc}

    A class for storing and manipulating font properties.

    The font properties are those described in the `W3C Cascading
    Style Sheet, Level 1
    <http://www.w3.org/TR/1998/REC-CSS2-19980512/>`_ font
    specification.  The six properties are:

      - family: A list of font names in decreasing order of priority.
        The items may include a generic font family name, either
        'serif', 'sans-serif', 'cursive', 'fantasy', or 'monospace'.
        In that case, the actual font to be used will be looked up
        from the associated rcParam.

      - style: Either 'normal', 'italic' or 'oblique'.

      - variant: Either 'normal' or 'small-caps'.

      - stretch: A numeric value in the range 0-1000 or one of
        'ultra-condensed', 'extra-condensed', 'condensed',
        'semi-condensed', 'normal', 'semi-expanded', 'expanded',
        'extra-expanded' or 'ultra-expanded'

      - weight: A numeric value in the range 0-1000 or one of
        'ultralight', 'light', 'normal', 'regular', 'book', 'medium',
        'roman', 'semibold', 'demibold', 'demi', 'bold', 'heavy',
        'extra bold', 'black'

      - size: Either an relative value of 'xx-small', 'x-small',
        'small', 'medium', 'large', 'x-large', 'xx-large' or an
        absolute font size, e.g., 12

    The default font property for TrueType fonts (as specified in the
    default rcParams) is::

      sans-serif, normal, normal, normal, normal, scalable.

    Alternatively, a font may be specified using an absolute path to a
    .ttf file, by using the *fname* kwarg.

    The preferred usage of font sizes is to use the relative values,
    e.g.,  'large', instead of absolute font sizes, e.g., 12.  This
    approach allows all text sizes to be made larger or smaller based
    on the font manager's default font size.

    This class will also accept a fontconfig_ pattern_, if it is the only
    argument provided.  This support does not require fontconfig to be
    installed.  We are merely borrowing its pattern syntax for use here.

    .. _fontconfig: https://www.freedesktop.org/wiki/Software/fontconfig/
    .. _pattern:
       https://www.freedesktop.org/software/fontconfig/fontconfig-user.html

    Note that Matplotlib's internal font manager and fontconfig use a
    different algorithm to lookup fonts, so the results of the same pattern
    may be different in Matplotlib than in other applications that use
    fontconfig.
    

## FontProperties.__init__#param:fname {trail}
if set, it's a hardcoded filename to use

## FontProperties.__init__#if:isinstance(family, str)/if:style is None and variant is None and weight is None and stretch is None and size is None and fname is None {lead}
Treat family as a fontconfig pattern if it is the only
parameter provided.

## FontProperties.get_family {doc}

        Return a list of font names that comprise the font family.
        

## FontProperties.get_name {doc}

        Return the name of the font that best matches the font properties.
        

## FontProperties.get_style {doc}

        Return the font style.  Values are: 'normal', 'italic' or 'oblique'.
        

## FontProperties.get_variant {doc}

        Return the font variant.  Values are: 'normal' or 'small-caps'.
        

## FontProperties.get_weight {doc}

        Set the font weight.  Options are: A numeric value in the
        range 0-1000 or one of 'light', 'normal', 'regular', 'book',
        'medium', 'roman', 'semibold', 'demibold', 'demi', 'bold',
        'heavy', 'extra bold', 'black'
        

## FontProperties.get_stretch {doc}

        Return the font stretch or width.  Options are: 'ultra-condensed',
        'extra-condensed', 'condensed', 'semi-condensed', 'normal',
        'semi-expanded', 'expanded', 'extra-expanded', 'ultra-expanded'.
        

## FontProperties.get_size {doc}

        Return the font size.
        

## FontProperties.get_file {doc}

        Return the filename of the associated font.
        

## FontProperties.get_fontconfig_pattern {doc}

        Get a fontconfig_ pattern_ suitable for looking up the font as
        specified with fontconfig's ``fc-match`` utility.

        This support does not require fontconfig to be installed or
        support for it to be enabled.  We are merely borrowing its
        pattern syntax for use here.
        

## FontProperties.set_family {doc}

        Change the font family.  May be either an alias (generic name
        is CSS parlance), such as: 'serif', 'sans-serif', 'cursive',
        'fantasy', or 'monospace', a real font name or a list of real
        font names.  Real font names are not supported when
        `text.usetex` is `True`.
        

## FontProperties.set_style {doc}

        Set the font style.  Values are: 'normal', 'italic' or 'oblique'.
        

## FontProperties.set_variant {doc}

        Set the font variant.  Values are: 'normal' or 'small-caps'.
        

## FontProperties.set_weight {doc}

        Set the font weight.  May be either a numeric value in the
        range 0-1000 or one of 'ultralight', 'light', 'normal',
        'regular', 'book', 'medium', 'roman', 'semibold', 'demibold',
        'demi', 'bold', 'heavy', 'extra bold', 'black'
        

## FontProperties.set_stretch {doc}

        Set the font stretch or width.  Options are: 'ultra-condensed',
        'extra-condensed', 'condensed', 'semi-condensed', 'normal',
        'semi-expanded', 'expanded', 'extra-expanded' or
        'ultra-expanded', or a numeric value in the range 0-1000.
        

## FontProperties.set_size {doc}

        Set the font size.  Either an relative value of 'xx-small',
        'x-small', 'small', 'medium', 'large', 'x-large', 'xx-large'
        or an absolute font size, e.g., 12.
        

## FontProperties.set_file {doc}

        Set the filename of the fontfile to use.  In this case, all
        other properties will be ignored.
        

## FontProperties.set_fontconfig_pattern {doc}

        Set the properties by parsing a fontconfig_ *pattern*.

        This support does not require fontconfig to be installed or
        support for it to be enabled.  We are merely borrowing its
        pattern syntax for use here.
        

## FontProperties.copy {doc}
Return a copy of self.

## JSONEncoder.default#if:isinstance(o, FontManager)/elif:isinstance(o, FontEntry)/try/assign:d["fname"] {lead}
Cache paths of fonts shipped with mpl relative to the mpl
data path, which helps in the presence of venvs.

## json_dump {doc}

    Dumps a data structure as JSON in the named file.

    Handles FontManager and its fields.  File paths that are children of the
    Matplotlib data path (typically, fonts shipped with Matplotlib) are stored
    relative to that data path (to remain valid across virtualenvs).
    

## json_load {doc}

    Loads a data structure as JSON from the named file.

    Handles FontManager and its fields.  Relative file paths are interpreted
    as being relative to the Matplotlib data path, and transformed into
    absolute paths.
    

## TempCache {doc}

    A class to store temporary caches that are (a) not saved to disk
    and (b) invalidated whenever certain font-related
    rcParams---namely the family lookup lists---are changed or the
    font cache is reloaded.  This avoids the expensive linear search
    through all fonts every time a font is looked up.
    

## TempCache.invalidating_rcparams {lead}
A list of rcparam names that, when changed, invalidated this
cache.

## FontManager {doc}

    On import, the :class:`FontManager` singleton instance creates a
    list of TrueType fonts based on the font properties: name, style,
    variant, weight, stretch, and size.  The :meth:`findfont` method
    does a nearest neighbor search to find the font that most closely
    matches the specification.  If no good enough match is found, a
    default font is returned.
    

## FontManager.__version__ {lead}
Increment this version number whenever the font cache data
format or behavior has changed and requires a existing font
cache files to be rebuilt.

## FontManager.__init__#for:pathname in ['TTFPATH', 'AFMPATH'] {lead}
 Create list of font paths

## FontManager.__init__#for:pathname in ['TTFPATH', 'AFMPATH']/if:pathname in os.environ/if:ttfpath.find(';') >= 0 {trail}
win32 style

## FontManager.__init__#for:pathname in ['TTFPATH', 'AFMPATH']/if:pathname in os.environ/if:ttfpath.find(';') >= 0/elif:ttfpath.find(':') >= 0 {trail}
unix style

## FontManager.__init__#call:_log.debug/arg:str(paths)/arg:paths {post}
 Load TrueType fonts and create font dictionary.

## FontManager.defaultFont#return {lead}
Lazily evaluated (findfont then caches the result) to avoid including
the venv path in the json serialization.

## FontManager.get_default_weight {doc}

        Return the default font weight.
        

## FontManager.get_default_size {doc}

        Return the default font size.
        

## FontManager.set_default_weight {doc}

        Set the default font weight.  The initial value is 'normal'.
        

## FontManager.score_family {lead}
Each of the scoring functions below should return a value between
0.0 (perfect match) and 1.0 (terrible match)

## FontManager.score_family {doc}

        Returns a match score between the list of font families in
        *families* and the font family name *family2*.

        An exact match at the head of the list returns 0.0.

        A match further down the list will return between 0 and 1.

        No match will return 1.0.
        

## FontManager.score_family#for:i, family1 in enumerate(families)/if:family1 in font_family_aliases/elif:family1 == family2/return {lead}
The score should be weighted by where in the
list the font was found.

## FontManager.score_style {doc}

        Returns a match score between *style1* and *style2*.

        An exact match returns 0.0.

        A match between 'italic' and 'oblique' returns 0.1.

        No match returns 1.0.
        

## FontManager.score_variant {doc}

        Returns a match score between *variant1* and *variant2*.

        An exact match returns 0.0, otherwise 1.0.
        

## FontManager.score_stretch {doc}

        Returns a match score between *stretch1* and *stretch2*.

        The result is the absolute value of the difference between the
        CSS numeric values of *stretch1* and *stretch2*, normalized
        between 0.0 and 1.0.
        

## FontManager.score_weight {doc}

        Returns a match score between *weight1* and *weight2*.

        The result is 0.0 if both weight1 and weight 2 are given as strings
        and have the same value.

        Otherwise, the result is the absolute value of the difference between
        the CSS numeric values of *weight1* and *weight2*, normalized between
        0.05 and 1.0.
        

## FontManager.score_weight#if:cbook._str_equal(weight1, weight2) {lead}
exact match of the weight names, e.g. weight1 == weight2 == "regular"

## FontManager.score_size {doc}

        Returns a match score between *size1* and *size2*.

        If *size2* (the size specified in the font file) is 'scalable', this
        function always returns 0.0, since any font size can be generated.

        Otherwise, the result is the absolute distance between *size1* and
        *size2*, normalized so that the usual range of font sizes (6pt -
        72pt) will lie between 0.0 and 1.0.
        

## FontManager.score_size#try~1 {lead}
Size value should have already been

## FontManager.findfont {doc}

        Find a font that most closely matches the given font properties.

        Parameters
        ----------
        prop : str or `~matplotlib.font_manager.FontProperties`
            The font properties to search for. This can be either a
            `.FontProperties` object or a string defining a
            `fontconfig patterns`_.

        fontext : {'ttf', 'afm'}, optional, default: 'ttf'
            The extension of the font file:

            - 'ttf': TrueType and OpenType fonts (.ttf, .ttc, .otf)
            - 'afm': Adobe Font Metrics (.afm)

        directory : str, optional
            If given, only search this directory and its subdirectories.
        fallback_to_default : bool
            If True, will fallback to the default font family (usually
            "DejaVu Sans" or "Helvetica") if the first lookup hard-fails.
        rebuild_if_missing : bool
            Whether to rebuild the font cache and search again if no match
            is found.

        Returns
        -------
        fontfile : str
            The filename of the best matching font.

        Notes
        -----
        This performs a nearest neighbor search.  Each font is given a
        similarity score to the target font properties.  The first font with
        the highest score is returned.  If no matches below a certain
        threshold are found, the default font (usually DejaVu Sans) is
        returned.

        The result is cached, so subsequent lookups don't have to
        perform the O(n) nearest neighbor search.

        See the `W3C Cascading Style Sheet, Level 1
        <http://www.w3.org/TR/1998/REC-CSS2-19980512/>`_ documentation
        for a description of the font finding algorithm.

        .. _fontconfig patterns:
           https://www.freedesktop.org/software/fontconfig/fontconfig-user.html

        

## FontManager.findfont#assign:rc_params {lead}
Pass the relevant rcParams (and the font manager, as `self`) to
_findfont_cached so to prevent using a stale cache entry after an
rcParam was changed.

## FontManager._findfont_cached#for:font in fontlist/assign:score {lead}
Matching family should have top priority, so multiply it by 10.

## FontManager._findfont_cached#if:best_font is None or best_score >= 10.0/if:fallback_to_default/else/call:_log.warning {lead}
This is a hard fail -- we can't find anything reasonable,
so just return the DejaVuSans.ttf

## is_opentype_cff_font {doc}

    Return whether the given font is a Postscript Compact Font Format Font
    embedded in an OpenType wrapper.  Used by the PostScript and PDF backends
    that can not subset these fonts.
    

## <module>#if:hasattr(os, "register_at_fork") {lead}
FT2Font objects cannot be used across fork()s because they reference the same
FT_Library object.  While invalidating *all* existing FT2Fonts after a fork
would be too complicated to be worth it, the main way FT2Fonts get reused is
via the cache of _get_font, which we can empty upon forking (in Py3.7+).
