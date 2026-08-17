---
style: sphinx
---

## <module> {doc}
Functions for Github API requests.

## fake_username {lead}
Keyring stores passwords by a 'username', but we're not storing a username and
password

## Obj {doc}
Dictionary with attribute access to names.

## post_gist {doc}
Post some text to a Gist, and return the URL.

## get_pull_request {doc}
get pull request info  by number
    

## get_pull_request_files {doc}
get list of files in a pull request

## get_paged_request {doc}
get a full list, handling APIv3's paging

## get_pulls_list {doc}
get pull request list

## get_issues_list {doc}
get issues list

## is_pull_request {doc}
Return True if the given issue is a pull request.

## iter_fields {lead}
encode_multipart_formdata is from urllib3.filepost
The only change is to iter_fields, to enforce S3's required key ordering

## encode_multipart_formdata {doc}

    Encode a dictionary of ``fields`` using the multipart/form-data mime format.

    :param fields:
        Dictionary of fields or list of (key, value) field tuples.  The key is
        treated as the field name, and the value as the body of the form-data
        bytes. If the value is a tuple of two elements, then the first element
        is treated as the filename of the form-data section.

        Field names and filenames must be unicode.

    :param boundary:
        If not specified, then a random boundary will be generated using
        :func:`mimetools.choose_boundary`.
    

## encode_multipart_formdata#import:io {lead}
copy requests imports in here:

## encode_multipart_formdata#for:fieldname, value in iter_fields(fields)/if:isinstance(data, int)/assign:data/arg:data {trail}
Backwards compatibility

## post_download {doc}
Upload a file to the GitHub downloads area
