---
style: numpy
---

## <module> {doc}

A module for finding, managing, and using fonts across platforms.

This module provides a single `FontManager` instance, ``fontManager``, that can
be shared across backends and platforms.  The `findfont`
function returns the best TrueType (TTF) font file in the local or
system font path that matches the specified `FontProperties`
instance.  The `FontManager` also handles Adobe Font Metrics
(AFM) font files for use by the PostScript backend.
The `FontManager.addfont` function adds a custom font from a file without
installing it into your operating system.

The design is based on the `W3C Cascading Style Sheet, Level 1 (CSS1)
font specification <http://www.w3.org/TR/1998/REC-CSS2-19980512/>`_.
Future versions may implement the Level 2 or 2.1 specifications.


## <module>#import:base64 {lead}
KNOWN ISSUES

  - documentation
  - font variant is untested
  - font stretch is incomplete
  - font size is incomplete
  - default font algorithm needs improvement and testing
  - setWeights function needs improvement
  - 'light' is an invalid weight value, remove it.

## _weight_regexes#item:("thin", 100) {lead}
From fontconfig's FcFreeTypeQueryFaceInternal; not the same as
weight_dict!

## _weight_regexes#item:("light", 300)/item:"light" {trail}
Needs to come *after* demi/semilight!

## _weight_regexes#item:("bold", 700)/item:"bold" {trail}
Needs to come *after* extra/super/ultrabold!

## _weight_regexes#item:("black", 900)/item:"black" {trail}
Needs to come *after* ultra/super/extrablack!

## <module>#try {lead}
OS Font paths

## <module>#try/except:Exception {trail}
Exceptions thrown by home() are not specified...

## <module>#try/except:Exception/assign:_HOME/arg:os.devnull {trail}
Just an arbitrary path with no children.

## X11FontDirectories#item:"/usr/X11R6/lib/X11/fonts/TTF/" {lead}
an old standard installation point

## X11FontDirectories#item:"/usr/share/fonts/" {lead}
here is the new standard location for fonts

## X11FontDirectories#item:"/usr/local/share/fonts/" {lead}
documented as a good place to install new fonts

## X11FontDirectories#item:"/usr/lib/openoffice/share/fonts/truetype/" {lead}
common application, not really useful

## X11FontDirectories#item:str((Path(os.environ.get('XDG_DATA_HOME') or _HOME / ".local/share")) / "fonts") {lead}
user fonts

## OSXFontDirectories#item:"/opt/local/share/fonts" {lead}
fonts installed via MacPorts

## OSXFontDirectories#item:str(_HOME / "Library/Fonts") {lead}
user fonts

## get_fontext_synonyms {doc}

    Return a list of file extensions that are synonyms for
    the given file extension *fileext*.
    

## list_fonts {doc}

    Return a list of all fonts matching any of the extensions, found
    recursively under the directory.
    

## list_fonts#return {lead}
os.walk ignores access errors, unlike Path.glob.

## win32FontDirectory {doc}

    Return the user-specified font directory for Win32.  This is
    looked up from the registry key ::

      \\HKEY_CURRENT_USER\Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders\Fonts

    If the key is not found, ``%WINDIR%\Fonts`` will be returned.
    

## _get_win32_installed_fonts {doc}
List the font paths known to the Windows registry.

## _get_win32_installed_fonts#for:domain, base_dirs in [ (winreg.HKEY_LOCAL_MACHINE, [win32FontDirectory()]), (winreg.HKEY_CURRENT_USER, MSUserFontDirectories), ] {lead~1}
Search and resolve fonts listed in the registry.

## _get_win32_installed_fonts#for:domain, base_dirs in [ (winreg.HKEY_LOCAL_MACHINE, [win32FontDirectory()]), (winreg.HKEY_CURRENT_USER, MSUserFontDirectories), ] {lead~2}
System.

## _get_win32_installed_fonts#for:domain, base_dirs in [ (winreg.HKEY_LOCAL_MACHINE, [win32FontDirectory()]), (winreg.HKEY_CURRENT_USER, MSUserFontDirectories), ] {lead~3}
User.

## _get_win32_installed_fonts#for:domain, base_dirs in [ (winreg.HKEY_LOCAL_MACHINE, [win32FontDirectory()]), (winreg.HKEY_CURRENT_USER, MSUserFontDirectories), ]/for:base_dir in base_dirs/for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/assign:key, value, tp {lead}
value may contain the filename of the font or its
absolute path.

## _get_win32_installed_fonts#for:domain, base_dirs in [ (winreg.HKEY_LOCAL_MACHINE, [win32FontDirectory()]), (winreg.HKEY_CURRENT_USER, MSUserFontDirectories), ]/for:base_dir in base_dirs/for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/try/assign:path {lead}
If value contains already an absolute path,
then it is not changed further.

## _get_win32_installed_fonts#for:domain, base_dirs in [ (winreg.HKEY_LOCAL_MACHINE, [win32FontDirectory()]), (winreg.HKEY_CURRENT_USER, MSUserFontDirectories), ]/for:base_dir in base_dirs/for:reg_path in MSFontDirectories/try/with:winreg.OpenKey(domain, reg_path)/for:j in range(winreg.QueryInfoKey(local)[1])/try/except:RuntimeError/continue {lead}
Don't fail with invalid entries.

## _get_fontconfig_fonts {doc}
Cache and list the font paths known to ``fc-list``.

## _get_fontconfig_fonts#try/if:b'--format' not in subprocess.check_output(['fc-list', '--help'])/call:_log.warning {lead}
fontconfig 2.7 implemented --format.

## findSystemFonts {doc}

    Search for fonts in the specified font paths.  If no paths are
    given, will use a standard set of system paths, as well as the
    list of fonts tracked by fontconfig if fontconfig is installed and
    available.  A list of TrueType fonts are returned by default with
    AFM fonts as an option.
    

## _fontentry_helper_repr_png#import:matplotlib.figure/item:Figure {trail}
Circular import.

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

## ttfFontProperty#assign:mac_key/item:1 {trail}
platform: macintosh

## ttfFontProperty#assign:mac_key/item:0~1 {trail}
id: roman

## ttfFontProperty#assign:mac_key/item:0~2 {trail}
langid: english

## ttfFontProperty#assign:ms_key/item:3 {trail}
platform: microsoft

## ttfFontProperty#assign:ms_key/item:1 {trail}
id: unicode_cs

## ttfFontProperty#assign:ms_key/item:0x0409 {trail}
langid: english_united_states

## ttfFontProperty#assign:sfnt2 {lead}
These tables are actually mac_roman-encoded, but mac_roman support may be
missing in some alternative Python implementations and we are only going
to look for ASCII substrings, where any ASCII-compatible encoding works
- or big-endian UTF-16, since important Microsoft fonts use that.

## ttfFontProperty#if:name.lower() in ['capitals', 'small-caps'] {lead~1}
 Variants are: small-caps and normal (default)

## ttfFontProperty#if:name.lower() in ['capitals', 'small-caps'] {lead~2}
 !!!!  Untested

## ttfFontProperty#assign:wws_subfamily {lead}
The weight-guessing algorithm is directly translated from fontconfig
2.13.1's FcFreeTypeQueryFaceInternal (fcfreetype.c).

## ttfFontProperty.get_weight {trail}
From fontconfig's FcFreeTypeQueryFaceInternal.

## ttfFontProperty.get_weight#assign:os2 {lead}
OS/2 table weight.

## ttfFontProperty.get_weight#try {lead}
PostScript font info weight.

## ttfFontProperty.get_weight#for:style in styles {lead}
Style name weight.

## ttfFontProperty.get_weight#if:font.style_flags & ft2font.BOLD/return {trail}
"bold"

## ttfFontProperty.get_weight#return {trail}
"medium", not "regular"!

## ttfFontProperty#if:any(word in sfnt4 for word in ['narrow', 'condensed', 'cond']) {lead}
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
    font : AFM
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

## FontProperties {doc}

    A class for storing and manipulating font properties.

    The font properties are the six properties described in the
    `W3C Cascading Style Sheet, Level 1
    <http://www.w3.org/TR/1998/REC-CSS2-19980512/>`_ font
    specification and *math_fontfamily* for math fonts:

    - family: A list of font names in decreasing order of priority.
      The items may include a generic font family name, either 'sans-serif',
      'serif', 'cursive', 'fantasy', or 'monospace'.  In that case, the actual
      font to be used will be looked up from the associated rcParam during the
      search process in `.findfont`. Default: :rc:`font.family`

    - style: Either 'normal', 'italic' or 'oblique'.
      Default: :rc:`font.style`

    - variant: Either 'normal' or 'small-caps'.
      Default: :rc:`font.variant`

    - stretch: A numeric value in the range 0-1000 or one of
      'ultra-condensed', 'extra-condensed', 'condensed',
      'semi-condensed', 'normal', 'semi-expanded', 'expanded',
      'extra-expanded' or 'ultra-expanded'. Default: :rc:`font.stretch`

    - weight: A numeric value in the range 0-1000 or one of
      'ultralight', 'light', 'normal', 'regular', 'book', 'medium',
      'roman', 'semibold', 'demibold', 'demi', 'bold', 'heavy',
      'extra bold', 'black'. Default: :rc:`font.weight`

    - size: Either a relative value of 'xx-small', 'x-small',
      'small', 'medium', 'large', 'x-large', 'xx-large' or an
      absolute font size, e.g., 10. Default: :rc:`font.size`

    - math_fontfamily: The family of fonts used to render math text.
      Supported values are: 'dejavusans', 'dejavuserif', 'cm',
      'stix', 'stixsans' and 'custom'. Default: :rc:`mathtext.fontset`

    Alternatively, a font may be specified using the absolute path to a font
    file, by using the *fname* kwarg.  However, in this case, it is typically
    simpler to just pass the path (as a `pathlib.Path`, not a `str`) to the
    *font* kwarg of the `.Text` object.

    The preferred usage of font sizes is to use the relative values,
    e.g.,  'large', instead of absolute font sizes, e.g., 12.  This
    approach allows all text sizes to be made larger or smaller based
    on the font manager's default font size.

    This class will also accept a fontconfig_ pattern_, if it is the only
    argument provided.  This support does not depend on fontconfig; we are
    merely borrowing its pattern syntax for use here.

    .. _fontconfig: https://www.freedesktop.org/wiki/Software/fontconfig/
    .. _pattern:
       https://www.freedesktop.org/software/fontconfig/fontconfig-user.html

    Note that Matplotlib's internal font manager and fontconfig use a
    different algorithm to lookup fonts, so the results of the same pattern
    may be different in Matplotlib than in other applications that use
    fontconfig.
    

## FontProperties.__init__#param:fname {trail}
if set, it's a hardcoded filename to use

## FontProperties.__init__#if:isinstance(family, str) and style is None and variant is None and weight is None and stretch is None and size is None and fname is None {lead}
Treat family as a fontconfig pattern if it is the only parameter
provided.  Even in that case, call the other setters first to set
attributes not specified by the pattern to the rcParams defaults.

## FontProperties._from_any {doc}

        Generic constructor which can build a `.FontProperties` from any of the
        following:

        - a `.FontProperties`: it is passed through as is;
        - `None`: a `.FontProperties` using rc values is used;
        - an `os.PathLike`: it is used as path to the font file;
        - a `str`: it is parsed as a fontconfig pattern;
        - a `dict`: it is passed as ``**kwargs`` to `.FontProperties`.
        

## FontProperties.get_family {doc}

        Return a list of individual font family names or generic family names.

        The font families or generic font families (which will be resolved
        from their respective rcParams when searching for a matching font) in
        the order of preference.
        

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

        This support does not depend on fontconfig; we are merely borrowing its
        pattern syntax for use here.
        

## FontProperties.set_family {doc}

        Change the font family.  Can be either an alias (generic name
        is CSS parlance), such as: 'serif', 'sans-serif', 'cursive',
        'fantasy', or 'monospace', a real font name or a list of real
        font names.  Real font names are not supported when
        :rc:`text.usetex` is `True`. Default: :rc:`font.family`
        

## FontProperties.set_style {doc}

        Set the font style.

        Parameters
        ----------
        style : {'normal', 'italic', 'oblique'}, default: :rc:`font.style`
        

## FontProperties.set_variant {doc}

        Set the font variant.

        Parameters
        ----------
        variant : {'normal', 'small-caps'}, default: :rc:`font.variant`
        

## FontProperties.set_weight {doc}

        Set the font weight.

        Parameters
        ----------
        weight : int or {'ultralight', 'light', 'normal', 'regular', 'book', \
'medium', 'roman', 'semibold', 'demibold', 'demi', 'bold', 'heavy', \
'extra bold', 'black'}, default: :rc:`font.weight`
            If int, must be in the range  0-1000.
        

## FontProperties.set_stretch {doc}

        Set the font stretch or width.

        Parameters
        ----------
        stretch : int or {'ultra-condensed', 'extra-condensed', 'condensed', \
'semi-condensed', 'normal', 'semi-expanded', 'expanded', 'extra-expanded', \
'ultra-expanded'}, default: :rc:`font.stretch`
            If int, must be in the range  0-1000.
        

## FontProperties.set_size {doc}

        Set the font size.

        Parameters
        ----------
        size : float or {'xx-small', 'x-small', 'small', 'medium', \
'large', 'x-large', 'xx-large'}, default: :rc:`font.size`
            If a float, the font size in points. The string values denote
            sizes relative to the default font size.
        

## FontProperties.set_file {doc}

        Set the filename of the fontfile to use.  In this case, all
        other properties will be ignored.
        

## FontProperties.set_fontconfig_pattern {doc}

        Set the properties by parsing a fontconfig_ *pattern*.

        This support does not depend on fontconfig; we are merely borrowing its
        pattern syntax for use here.
        

## FontProperties.get_math_fontfamily {doc}

        Return the name of the font family used for math text.

        The default font is :rc:`mathtext.fontset`.
        

## FontProperties.set_math_fontfamily {doc}

        Set the font family for text in math mode.

        If not set explicitly, :rc:`mathtext.fontset` will be used.

        Parameters
        ----------
        fontfamily : str
            The name of the font family.

            Available font families are defined in the
            matplotlibrc.template file
            :ref:`here <customizing-with-matplotlibrc-files>`

        See Also
        --------
        .text.Text.get_math_fontfamily
        

## FontProperties.set_math_fontfamily#if:fontfamily is None/else/call:_api.check_in_list {lead}
_check_in_list() Validates the parameter math_fontfamily as
if it were passed to rcParams['mathtext.fontset']

## FontProperties.copy {doc}
Return a copy of self.

## FontProperties.set_name {lead}
Aliases

## _JSONEncoder.default#if:isinstance(o, FontManager)/elif:isinstance(o, FontEntry)/try/assign:d["fname"] {lead}
Cache paths of fonts shipped with Matplotlib relative to the
Matplotlib data path, which helps in the presence of venvs.

## json_dump {doc}

    Dump `FontManager` *data* as JSON to the file named *filename*.

    See Also
    --------
    json_load

    Notes
    -----
    File paths that are children of the Matplotlib data path (typically, fonts
    shipped with Matplotlib) are stored relative to that data path (to remain
    valid across virtualenvs).

    This function temporarily locks the output file to prevent multiple
    processes from overwriting one another's output.
    

## json_load {doc}

    Load a `FontManager` from the JSON file named *filename*.

    See Also
    --------
    json_dump
    

## FontManager {doc}

    On import, the `FontManager` singleton instance creates a list of ttf and
    afm fonts and caches their `FontProperties`.  The `FontManager.findfont`
    method does a nearest neighbor search to find the font that most closely
    matches the specification.  If no good enough match is found, the default
    font is returned.

    Fonts added with the `FontManager.addfont` method will not persist in the
    cache; therefore, `addfont` will need to be called every time Matplotlib is
    imported. This method should only be used if and when a font cannot be
    installed on your operating system by other means.

    Notes
    -----
    The `FontManager.addfont` method must be called on the global `FontManager`
    instance.

    Example usage::

        import matplotlib.pyplot as plt
        from matplotlib import font_manager

        font_dirs = ["/resources/fonts"]  # The path to the custom font file.
        font_files = font_manager.findSystemFonts(fontpaths=font_dirs)

        for font_file in font_files:
            font_manager.fontManager.addfont(font_file)
    

## FontManager.__version__ {lead}
Increment this version number whenever the font cache data
format or behavior has changed and requires an existing font
cache files to be rebuilt.

## FontManager.__init__#assign:paths {lead}
Create list of font paths.

## FontManager.__init__#assign:timer {lead}
Delay the warning by 5s.

## FontManager.addfont {doc}

        Cache the properties of the font at *path* to make it available to the
        `FontManager`.  The type of font is inferred from the path suffix.

        Parameters
        ----------
        path : str or path-like

        Notes
        -----
        This method is useful for adding a custom font without installing it in
        your operating system. See the `FontManager` singleton instance for
        usage and caveats about this function.
        

## FontManager.addfont#assign:path {lead}
Convert to string in case of a path as
afmFontProperty and FT2Font expect this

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

        Return a match score between the list of font families in
        *families* and the font family name *family2*.

        An exact match at the head of the list returns 0.0.

        A match further down the list will return between 0 and 1.

        No match will return 1.0.
        

## FontManager.score_family#for:i, family1 in enumerate(families)/if:family1 in font_family_aliases/elif:family1 == family2/return {lead}
The score should be weighted by where in the
list the font was found.

## FontManager.score_style {doc}

        Return a match score between *style1* and *style2*.

        An exact match returns 0.0.

        A match between 'italic' and 'oblique' returns 0.1.

        No match returns 1.0.
        

## FontManager.score_variant {doc}

        Return a match score between *variant1* and *variant2*.

        An exact match returns 0.0, otherwise 1.0.
        

## FontManager.score_stretch {doc}

        Return a match score between *stretch1* and *stretch2*.

        The result is the absolute value of the difference between the
        CSS numeric values of *stretch1* and *stretch2*, normalized
        between 0.0 and 1.0.
        

## FontManager.score_weight {doc}

        Return a match score between *weight1* and *weight2*.

        The result is 0.0 if both weight1 and weight 2 are given as strings
        and have the same value.

        Otherwise, the result is the absolute value of the difference between
        the CSS numeric values of *weight1* and *weight2*, normalized between
        0.05 and 1.0.
        

## FontManager.score_weight#if:cbook._str_equal(weight1, weight2) {lead}
exact match of the weight names, e.g. weight1 == weight2 == "regular"

## FontManager.score_size {doc}

        Return a match score between *size1* and *size2*.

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

        fontext : {'ttf', 'afm'}, default: 'ttf'
            The extension of the font file:

            - 'ttf': TrueType and OpenType fonts (.ttf, .ttc, .otf)
            - 'afm': Adobe Font Metrics (.afm)

        directory : str, optional
            If given, only search this directory and its subdirectories.

        fallback_to_default : bool
            If True, will fall back to the default font family (usually
            "DejaVu Sans" or "Helvetica") if the first lookup hard-fails.

        rebuild_if_missing : bool
            Whether to rebuild the font cache and search again if the first
            match appears to point to a nonexisting font (i.e., the font cache
            contains outdated entries).

        Returns
        -------
        str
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

## FontManager.get_font_names {doc}
Return the list of available fonts.

## FontManager._find_fonts_by_props {doc}

        Find font families that most closely match the given properties.

        Parameters
        ----------
        prop : str or `~matplotlib.font_manager.FontProperties`
            The font properties to search for. This can be either a
            `.FontProperties` object or a string defining a
            `fontconfig patterns`_.

        fontext : {'ttf', 'afm'}, default: 'ttf'
            The extension of the font file:

            - 'ttf': TrueType and OpenType fonts (.ttf, .ttc, .otf)
            - 'afm': Adobe Font Metrics (.afm)

        directory : str, optional
            If given, only search this directory and its subdirectories.

        fallback_to_default : bool
            If True, will fall back to the default font family (usually
            "DejaVu Sans" or "Helvetica") if none of the families were found.

        rebuild_if_missing : bool
            Whether to rebuild the font cache and search again if the first
            match appears to point to a nonexisting font (i.e., the font cache
            contains outdated entries).

        Returns
        -------
        list[str]
            The paths of the fonts found

        Notes
        -----
        This is an extension/wrapper of the original findfont API, which only
        returns a single font for given font properties. Instead, this API
        returns a dict containing multiple fonts and their filepaths
        which closely match the given font properties.  Since this internally
        uses the original API, there's no change to the logic of performing the
        nearest neighbor search.  See `findfont` for more details.
        

## FontManager._find_fonts_by_props#for:family in prop.get_family()/call:cprop.set_family/arg:family {trail}
set current prop's family

## FontManager._find_fonts_by_props#for:family in prop.get_family()/try/call:fpaths.append/arg:self.findfont( cprop, fontext, directory, fallback_to_default=False, rebuild_if_missing=rebuild_if_missing, )/arg:fallback_to_default {trail}
don't fallback to default

## FontManager._find_fonts_by_props#if:not fpaths {lead}
only add default family if no other font was found and
fallback_to_default is enabled

## FontManager._findfont_cached#for:font in fontlist/assign:score {lead}
Matching family should have top priority, so multiply it by 10.

## FontManager._findfont_cached#if:best_font is None or best_score >= 10.0/if:fallback_to_default/else/return {lead}
This return instead of raise is intentional, as we wish to
cache the resulting exception, which will not occur if it was
actually raised.

## FontManager._findfont_cached#if:not os.path.isfile(result)/if:rebuild_if_missing/call:vars(self).update {lead}
Replace self by the new fontmanager, because users may have
a reference to this specific instance.
TODO: _load_fontmanager should really be (used by) a method
modifying the instance in place.

## FontManager._findfont_cached#if:not os.path.isfile(result)/if:rebuild_if_missing/else/return {lead}
This return instead of raise is intentional, as we wish to
cache the resulting exception, which will not occur if it was
actually raised.

## is_opentype_cff_font {doc}

    Return whether the given font is a Postscript Compact Font Format Font
    embedded in an OpenType wrapper.  Used by the PostScript and PDF backends
    that can not subset these fonts.
    

## <module>#if:hasattr(os, "register_at_fork") {lead}
FT2Font objects cannot be used across fork()s because they reference the same
FT_Library object.  While invalidating *all* existing FT2Fonts after a fork
would be too complicated to be worth it, the main way FT2Fonts get reused is
via the cache of _get_font, which we can empty upon forking (not on Windows,
which has no fork() or register_at_fork()).

## _cached_realpath#return {lead}
Resolving the path avoids embedding the font twice in pdf/ps output if a
single font is selected using two different relative paths.

## get_font {doc}

    Get an `.ft2font.FT2Font` object given a list of file paths.

    Parameters
    ----------
    font_filepaths : Iterable[str, Path, bytes], str, Path, bytes
        Relative or absolute paths to the font files to be used.

        If a single string, bytes, or `pathlib.Path`, then it will be treated
        as a list with that entry only.

        If more than one filepath is passed, then the returned FT2Font object
        will fall back through the fonts, in the order given, to find a needed
        glyph.

    Returns
    -------
    `.ft2font.FT2Font`

    

## get_font#return/arg:paths {lead}
must be a tuple to be cached

## get_font#return/arg:thread_id {lead}
also key on the thread ID to prevent segfaults with multi-threading
