---
style: plain
---

## <module> {doc}
Email backend that writes messages to a file.

## EmailBackend.__init__#if:not isinstance(self.file_path, six.string_types) {lead}
Make sure self.file_path is a string.

## EmailBackend.__init__#if:os.path.exists(self.file_path) and not os.path.isdir(self.file_path) {lead}
Make sure that self.file_path is an directory if it exists.

## EmailBackend.__init__#if:os.path.exists(self.file_path) and not os.path.isdir(self.file_path)/elif:not os.path.exists(self.file_path) {lead}
Try to create it, if it not exists.

## EmailBackend.__init__#if:not os.access(self.file_path, os.W_OK) {lead}
Make sure that self.file_path is writable.

## EmailBackend.__init__#assign:kwargs['stream'] {lead}
Finally, call super().
Since we're using the console-based backend as a base,
force the stream to be None, so we don't default to stdout

## EmailBackend._get_filename {doc}
Return a unique file name.
