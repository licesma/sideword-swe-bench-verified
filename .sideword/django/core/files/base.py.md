---
style: plain
---

## File.__nonzero__ {trail}
Python 2 compatibility

## File.chunks {doc}

        Read the file and yield chunks of ``chunk_size`` bytes (defaults to
        ``UploadedFile.DEFAULT_CHUNK_SIZE``).
        

## File.multiple_chunks {doc}

        Returns ``True`` if you can expect multiple chunks.

        NB: If a particular file representation is in memory, subclasses should
        always return ``False`` -- there's no good reason to read from memory in
        chunks.
        

## File.__iter__#assign:buffer_ {lead}
Iterate over this file-like object by newlines

## File.__iter__#for:chunk in self.chunks()/for:line in chunk.splitlines(True)/if:buffer_/if:endswith_cr(buffer_) and not equals_lf(line)/yield {lead}
Line split after a \r newline; yield buffer_.

## File.__iter__#for:chunk in self.chunks()/for:line in chunk.splitlines(True)/if:buffer_/if:endswith_cr(buffer_) and not equals_lf(line)/yield {post}
Continue with line.

## File.__iter__#for:chunk in self.chunks()/for:line in chunk.splitlines(True)/if:buffer_/if:endswith_cr(buffer_) and not equals_lf(line)/else/assign:line {lead}
Line either split without a newline (line
continues after buffer_) or with \r\n
newline (line == b'\n').

## File.__iter__#for:chunk in self.chunks()/for:line in chunk.splitlines(True)/if:buffer_/assign:buffer_ {lead}
buffer_ handled, clear it.

## File.__iter__#for:chunk in self.chunks()/for:line in chunk.splitlines(True)/if:endswith_lf(line) {lead}
If this is the end of a \n or \r\n line, yield.

## ContentFile {doc}

    A File-like object that takes just raw content, rather than an actual file.
    

## ContentFile.__nonzero__ {trail}
Python 2 compatibility

## endswith_cr {doc}

    Return True if line (a text or byte string) ends with '\r'.
    

## endswith_lf {doc}

    Return True if line (a text or byte string) ends with '\n'.
    

## equals_lf {doc}

    Return True if line (a text or byte string) equals '\n'.
    
