---
style: numpy
---

## download_or_cache {doc}

    Get bytes from the given url or local cache.

    Parameters
    ----------
    url : str
        The url to download.
    sha : str
        The sha256 of the file.

    Returns
    -------
    BytesIO
        The file loaded into memory.
    

## download_or_cache#if:cache_dir is not None~1 {trail}
Try to read from cache.

## download_or_cache#if:cache_dir is not None~2 {trail}
Try to cache the downloaded file.

## _get_xdg_cache_dir {doc}

    Return the XDG cache directory.

    See
    https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html
    

## _get_xdg_cache_dir#if:not cache_dir/if:cache_dir.startswith("~/") {trail}
Expansion failed.
