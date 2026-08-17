---
style: plain
---

## <module> {lead}
Copyright (c) 2005-2010 ActiveState Software Inc.
Copyright (c) 2013 Eddy Petrișor

## <module> {doc~1}

This file is directly from
https://github.com/ActiveState/appdirs/blob/3fe6a83776843a46f20c2e5587afcffe05e03b39/appdirs.py

The license of https://github.com/ActiveState/appdirs copied below:


\# This is the MIT license

Copyright (c) 2010 ActiveState Software Inc.

Permission is hereby granted, free of charge, to any person obtaining a
copy of this software and associated documentation files (the
"Software"), to deal in the Software without restriction, including
without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to
permit persons to whom the Software is furnished to do so, subject to
the following conditions:

The above copyright notice and this permission notice shall be included
in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS
OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.


## <module> {doc~2}
Utilities for determining application-specific dirs.

See <https://github.com/ActiveState/appdirs> for details and usage.


## <module>#expr:"""Utilities for determining application-specific dirs. See <https://github.com/ActiveState/appdirs> for details and usage. """ {post}
Dev Notes:
- MSDN on where to store app data files:
  http://support.microsoft.com/default.aspx?scid=kb;en-us;310294#XSLTH3194121123120121120120
- Mac OS X: http://developer.apple.com/documentation/MacOSX/Conceptual/BPFileSystem/index.html
- XDG spec for Un*x: https://standards.freedesktop.org/basedir-spec/basedir-spec-latest.html

## <module>#if:sys.platform.startswith('java')/if:os_name.startswith('Windows') {trail}
"Windows XP", "Windows 7", etc.

## <module>#if:sys.platform.startswith('java')/if:os_name.startswith('Windows')/elif:os_name.startswith('Mac') {trail}
"Mac OS X", etc.

## <module>#if:sys.platform.startswith('java')/if:os_name.startswith('Windows')/else {trail}
"Linux", "SunOS", "FreeBSD", etc.

## <module>#if:sys.platform.startswith('java')/if:os_name.startswith('Windows')/else/assign:system {lead}
Setting this to "linux2" is not ideal, but only Windows or Mac
are actually checked for and the rest of the module expects
*sys.platform* style strings.

## user_cache_dir {doc}
Return full path to the user-specific cache dir for this application.

        "appname" is the name of application.
            If None, just the system directory is returned.
        "appauthor" (only used on Windows) is the name of the
            appauthor or distributing body for this application. Typically
            it is the owning company name. This falls back to appname. You may
            pass False to disable it.
        "version" is an optional version path element to append to the
            path. You might want to use this if you want multiple versions
            of your app to be able to run independently. If used, this
            would typically be "<major>.<minor>".
            Only applied when appname is present.
        "opinion" (boolean) can be False to disable the appending of
            "Cache" to the base app data dir for Windows. See
            discussion below.

    Typical user cache directories are:
        Mac OS X:   ~/Library/Caches/<AppName>
        Unix:       ~/.cache/<AppName> (XDG default)
        Win XP:     C:\Documents and Settings\<username>\Local Settings\Application Data\<AppAuthor>\<AppName>\Cache
        Vista:      C:\Users\<username>\AppData\Local\<AppAuthor>\<AppName>\Cache

    On Windows the only suggestion in the MSDN docs is that local settings go in
    the `CSIDL_LOCAL_APPDATA` directory. This is identical to the non-roaming
    app data dir (the default returned by `user_data_dir` above). Apps typically
    put cache data somewhere *under* the given dir here. Some examples:
        ...\Mozilla\Firefox\Profiles\<ProfileName>\Cache
        ...\Acme\SuperApp\Cache\1.0
    OPINION: This function appends "Cache" to the `CSIDL_LOCAL_APPDATA` value.
    This can be disabled with the `opinion=False` option.
    

## _get_win_folder_from_registry {lead}
---- internal support stuff

## _get_win_folder_from_registry {doc}
This is a fallback technique at best. I'm not sure if using the
    registry for this guarantees us the correct answer for all CSIDL_*
    names.
    

## _get_win_folder_with_pywin32#try {lead}
Try to make this a unicode path because SHGetFolderPath does
not return unicode strings when there is unicode data in the
path.

## _get_win_folder_with_pywin32#try/assign:has_high_char {lead}
Downgrade to short path name if have highbit chars. See
<http://bugs.activestate.com/show_bug.cgi?id=85099>.

## _get_win_folder_with_ctypes#assign:has_high_char {lead}
Downgrade to short path name if have highbit chars. See
<http://bugs.activestate.com/show_bug.cgi?id=85099>.

## _get_win_folder_with_jna#assign:has_high_char {lead}
Downgrade to short path name if have highbit chars. See
<http://bugs.activestate.com/show_bug.cgi?id=85099>.
