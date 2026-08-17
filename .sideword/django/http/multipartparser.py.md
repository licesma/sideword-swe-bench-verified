---
style: plain
---

## <module> {doc}

Multi-part parsing for file uploads.

Exposes one class, ``MultiPartParser``, which feeds chunks of uploaded data to
file upload handlers for processing.


## InputStreamExhausted {doc}

    No more reads are allowed from this device.
    

## MultiPartParser {doc}

    A rfc2388 multipart/form-data parser.

    ``MultiValueDict.parse()`` reads the input stream in ``chunk_size`` chunks
    and returns a tuple of ``(MultiValueDict(POST), MultiValueDict(FILES))``.
    

## MultiPartParser.__init__ {doc}

        Initialize the MultiPartParser object.

        :META:
            The standard ``META`` dictionary in Django request objects.
        :input_data:
            The raw post data, as a file-like object.
        :upload_handlers:
            A list of UploadHandler instances that perform operations on the
            uploaded data.
        :encoding:
            The encoding with which to treat the incoming data.
        

## MultiPartParser.__init__#assign:content_type {lead}
Content-Type should contain multipart and the boundary information.

## MultiPartParser.__init__#try~1 {lead}
Parse the header to get the boundary to split the parts.

## MultiPartParser.__init__#try~2 {lead}
Content-Length should contain the length of the body we are about
to receive.

## MultiPartParser.__init__#if:content_length < 0/raise:MultiPartParserError {lead}
This means we shouldn't continue...raise an error.

## MultiPartParser.__init__#assign:possible_sizes {lead}
For compatibility with low-level network APIs (with 32-bit integers),
the chunk size should be < 2^31, but still divisible by 4.

## MultiPartParser.parse {doc}

        Parse the POST data and break it into a FILES MultiValueDict and a POST
        MultiValueDict.

        Return a tuple containing the POST and FILES dictionary, respectively.
        

## MultiPartParser.parse#if:self._content_length == 0 {lead}
HTTP spec says that Content-Length >= 0 is valid
handling content-length == 0 before continuing

## MultiPartParser.parse#for:handler in handlers {lead}
See if any of the handlers take care of the parsing.
This allows overriding everything if need be.

## MultiPartParser.parse#for:handler in handlers/if:result is not None {lead}
Check to see if it was handled

## MultiPartParser._post {lead}
Create the data structures to be used later.

## MultiPartParser.parse#assign:stream {lead}
Instantiate the parser and stream:

## MultiPartParser.parse#assign:old_field_name {lead}
Whether or not to signal a file-completion at the beginning of the loop.

## MultiPartParser.parse#assign:num_bytes_read {lead}
Number of bytes that have been read.

## MultiPartParser.parse#assign:num_post_keys {lead}
To count the number of keys in the request.

## MultiPartParser.parse#assign:read_size {lead}
To limit the amount of data read from the request.

## MultiPartParser.parse#assign:uploaded_file {lead}
Whether a file upload is finished.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:old_field_name/call:self.handle_file_complete {lead}
We run this at the beginning of the next loop
since we cannot be sure a file is complete until
we hit the next boundary/part of the multipart content.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/assign:num_post_keys {lead}
Avoid storing more than DATA_UPLOAD_MAX_NUMBER_FIELDS.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/if:settings.DATA_UPLOAD_MAX_MEMORY_SIZE is not None {lead}
Avoid reading more than DATA_UPLOAD_MAX_MEMORY_SIZE.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/if:transfer_encoding == 'base64' {lead}
This is a post field, we can just set it in the post

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/assign:num_bytes_read {lead}
Add two here to make the check consistent with the
x-www-form-urlencoded check that includes '&='.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/elif:item_type == FILE/assign:file_name {lead}
This is a file, use the handler...

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/elif:item_type == FILE/try~2/for:chunk in field_stream/if:transfer_encoding == 'base64'/assign:stripped_chunk {lead}
We only special-case base64 transfer encoding
We should always decode base64 chunks by multiple of 4,
ignoring whitespace.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/elif:item_type == FILE/try~2/for:chunk in field_stream/if:transfer_encoding == 'base64'/try/except:Exception/raise:MultiPartParserError {lead}
Since this is only a chunk, any error is an unfixable error.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/elif:item_type == FILE/try~2/for:chunk in field_stream/for:i, handler in enumerate(handlers)/if:chunk is None/break {lead}
Don't continue if the chunk received by
the handler is None.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/elif:item_type == FILE/try~2/except:SkipFile/call:exhaust {lead}
Just use up the rest of this file...

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/elif:item_type == FILE/try~2/else/assign:old_field_name {lead}
Handle file upload completions on next iteration.

## MultiPartParser.parse#try/for:item_type, meta_data, field_stream in Parser(stream, self._boundary)/if:item_type == FIELD/else/call:exhaust {lead}
If this is neither a FIELD or a FILE, just exhaust the stream.

## MultiPartParser.parse#try/else/call:exhaust {lead}
Make sure that the request data is all fed

## MultiPartParser.parse#call:any {lead}
Signal that the upload has completed.
any() shortcircuits if a handler's upload_complete() returns a value.

## MultiPartParser.handle_file_complete {doc}

        Handle all the signaling that takes place when a file is complete.
        

## MultiPartParser.handle_file_complete#for:i, handler in enumerate(self._upload_handlers)/if:file_obj/call:self._files.appendlist {lead}
If it returns a file object, then set the files dict.

## MultiPartParser.sanitize_file_name {doc}

        Sanitize the filename of an upload.

        Remove all possible path separators, even though that might remove more
        than actually required by the target system. Filenames that could
        potentially cause problems (current/parent dir) are also discarded.

        It should be noted that this function could still return a "filepath"
        like "C:some_file.txt" which is handled later on by the storage layer.
        So while this function does sanitize filenames to some extent, the
        resulting filename should still be considered as untrusted user input.
        

## MultiPartParser._close_files#for:handler in self._upload_handlers {lead}
Free up all file handles.
FIXME: this currently assumes that upload handlers store the file as 'file'
We should document that... (Maybe add handler.free_file to complement new_file)

## LazyStream {doc}

    The LazyStream wrapper allows one to get and "unget" bytes from a stream.

    Given a producer object (an iterator that yields bytestrings), the
    LazyStream object will support iteration, reading, and keeping a "look-back"
    variable in case you need to "unget" some bytes.
    

## LazyStream.__init__ {doc}

        Every LazyStream must have a producer when instantiated.

        A producer is an iterable that returns a string each time it
        is called.
        

## LazyStream.read.parts#if:remaining is None {lead}
do the whole thing in one shot if no limit was provided.

## LazyStream.read.parts#while:remaining != 0 {lead}
otherwise do some bookkeeping to return exactly enough
of the stream and stashing any extra content we get from
the producer

## LazyStream.__next__ {doc}

        Used when the exact number of bytes to read is unimportant.

        Return whatever chunk is conveniently returned from the iterator.
        Useful to avoid unnecessary bookkeeping if performance is an issue.
        

## LazyStream.close {doc}

        Used to invalidate/disable this lazy stream.

        Replace the producer with an empty list. Any leftover bytes that have
        already been read will still be reported upon read() and/or next().
        

## LazyStream.unget {doc}

        Place bytes back onto the front of the lazy stream.

        Future calls to read() will return those bytes first. The
        stream position and thus tell() will be rewound.
        

## LazyStream._update_unget_history {doc}

        Update the unget history as a sanity check to see if we've pushed
        back the same number of bytes in one chunk. If we keep ungetting the
        same number of bytes many times (here, 50), we're mostly likely in an
        infinite loop of some sort. This is usually caused by a
        maliciously-malformed MIME request.
        

## ChunkIter {doc}

    An iterable that will yield chunks of data. Given a file-like object as the
    constructor, yield chunks of read operations from that object.
    

## InterBoundaryIter {doc}

    A Producer that will iterate over boundaries.
    

## BoundaryIter {doc}

    A Producer that is sensitive to boundaries.

    Will happily yield bytes until a boundary is found. Will yield the bytes
    before the boundary, throw away the boundary bytes themselves, and push the
    post-boundary bytes back on the stream.

    The future calls to next() after locating the boundary will raise a
    StopIteration exception.
    

## BoundaryIter._rollback {lead}
rollback an additional six bytes because the format is like
this: CRLF<boundary>[--CRLF]

## BoundaryIter.__init__#assign:unused_char {lead}
Try to use mx fast string search if available. Otherwise
use Python find. Wrap the latter for consistency.

## BoundaryIter.__next__#if:boundary/else/if:not chunk[:-rollback] {lead}
make sure we don't treat a partial boundary (and
its separators) as data

## BoundaryIter.__next__#if:boundary/else/if:not chunk[:-rollback] {trail}
and len(chunk) >= (len(self._boundary) + 6):

## BoundaryIter.__next__#if:boundary/else/if:not chunk[:-rollback]/assign:self._done {lead}
There's nothing left, we should just return and mark as done.

## BoundaryIter._find_boundary {doc}

        Find a multipart boundary in data.

        Should no boundary exist in the data, return None. Otherwise, return
        a tuple containing the indices of the following:
         * the end of current encapsulation
         * the start of the next encapsulation
        

## BoundaryIter._find_boundary#if:index < 0/else/assign:last~1 {lead}
backup over CRLF

## exhaust {doc}
Exhaust an iterator or stream.

## exhaust#call:collections.deque/arg:iterator {trail}
consume iterator quickly.

## parse_boundary_stream {doc}

    Parse one and exactly one stream that encapsulates a boundary.
    

## parse_boundary_stream#assign:chunk {lead}
Stream at beginning of header, look for end of header
and parse it if found. The header must fit within one
chunk.

## parse_boundary_stream#assign:header_end {lead}
'find' returns the top of these four bytes, so we'll
need to munch them later to prevent them from polluting
the payload.

## parse_boundary_stream#if:header_end == -1/call:stream.unget {lead}
we find no header, so we just mark this fact and pass on
the stream verbatim

## parse_boundary_stream#call:stream.unget {lead}
here we place any excess chunk back onto the stream, as
well as throwing away the CRLFCRLF bytes from above.

## parse_boundary_stream#for:line in header.split(b'\r\n') {lead}
Eliminate blank lines

## parse_boundary_stream#for:line in header.split(b'\r\n')/try {lead}
This terminology ("main value" and "dictionary of
parameters") is from the Python docs.

## Parser.__iter__#for:sub_stream in boundarystream/yield {lead}
Iterate over each part

## parse_header {doc}

    Parse the header into a key-value.

    Input (line): bytes, output: str for key/name, bytes for values which
    will be decoded later.
    

## parse_header#for:p in plist/if:i >= 0/if:name.endswith('*')/assign:name {lead}
Lang/encoding embedded in the value (like "filename*=UTF-8''file.ext")
http://tools.ietf.org/html/rfc2231#section-4
