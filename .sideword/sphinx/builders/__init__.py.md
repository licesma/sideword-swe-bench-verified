---
style: plain
---

## <module> {doc}
Builder superclass for all builders.

## <module>#import:sphinx~1 {lead}
side effect: registers roles and directives

## Builder {doc}

    Builds target formats from the reST sources.
    

## Builder.name {lead}
: The builder's name, for the -b command line option.

## Builder.format {lead}
: The builder's output format, or '' if no document output is produced.

## Builder.epilog {lead}
: The message emitted upon successful build completion. This can be a
: printf-style template string with the following keys: ``outdir``,
: ``project``

## Builder.default_translator_class {lead}
: default translator class for the builder.  This can be overridden by
: :py:meth:`~sphinx.application.Sphinx.set_translator`.

## Builder.versioning_method {lead}
doctree versioning method

## Builder.allow_parallel {lead}
: allow parallel write_doc() calls

## Builder.use_message_catalog {lead}
support translation

## Builder.supported_image_types {lead}
: The list of MIME types of image formats supported by the builder.
: Image files are searched in the order in which they appear here.

## Builder.supported_remote_images {lead}
: The builder supports remote images or not.

## Builder.supported_data_uri_images {lead}
: The builder supports data URIs or not.

## Builder.images {lead}
images that need to be copied over (source -> dest)

## Builder.imagedir {lead}
basename of images directory

## Builder.imgpath {lead}
relative path to image directory from current docname (used at writing docs)

## Builder.parallel_ok {lead}
these get set later

## Builder.get_translator_class {doc}
Return a class of translator.

## Builder.create_translator {doc}
Return an instance of translator.

        This method returns an instance of ``default_translator_class`` by default.
        Users can replace the translator class with ``app.set_translator()`` API.
        

## Builder.init {lead}
helper methods

## Builder.init {doc}
Load necessary templates and perform initialization.  The default
        implementation does nothing.
        

## Builder.create_template_bridge {doc}
Return the template bridge configured.

## Builder.get_target_uri {doc}
Return the target URI for a document name.

        *typ* can be used to qualify the link characteristic for individual
        builders.
        

## Builder.get_relative_uri {doc}
Return a relative URI between two source filenames.

        May raise environment.NoUri if there's no way to return a sensible URI.
        

## Builder.get_outdated_docs {doc}
Return an iterable of output files that are outdated, or a string
        describing what an update build will build.

        If the builder does not output individual files corresponding to
        source files, return a string here.  If it does, return an iterable
        of those files that need to be written.
        

## Builder.get_asset_paths {doc}
Return list of paths for assets (ex. templates, CSS, etc.).

## Builder.post_process_images {doc}
Pick the best candidate for all image URIs.

## Builder.post_process_images#for:node in doctree.findall(nodes.image)/if:'?' in node['candidates']/continue {lead}
don't rewrite nonlocal image URIs

## Builder.post_process_images#for:node in doctree.findall(nodes.image)/if:candidate not in self.env.images/continue {lead}
non-existing URI; let it alone

## Builder.compile_catalogs {lead}
compile po methods

## Builder.compile_update_catalogs {lead}
TODO(stephenfin): This would make more sense as 'compile_outdated_catalogs'

## Builder.build_all {lead}
build methods

## Builder.build_all {doc}
Build all source files.

## Builder.build_specific {doc}
Only rebuild as much as needed for changes in the *filenames*.

## Builder.build_update {doc}
Only rebuild what was changed or added since last build.

## Builder.build {doc}
Main build method.

        First updates the environment, and then calls
        :meth:`!write`.
        

## Builder.build#with:logging.pending_warnings() {lead}
while reading, collect all warnings from docutils

## Builder.build#if:updated_docnames/import:sphinx.application {lead}
save the environment

## Builder.build#if:updated_docnames/assign:self.app.phase {lead}
global actions

## Builder.build#if:docnames and docnames != ['__all__'] {lead}
filter "docnames" (list of outdated files) by the updated
found_docs of the environment; this will remove docs that
have since been removed

## Builder.build#if:parallel_available and self.app.parallel > 1 and self.allow_parallel {lead}
determine if we can write in parallel

## Builder.build#assign:self.finish_tasks {lead}
 create a task executor to use for misc. "finish-up" tasks
if self.parallel_ok:
    self.finish_tasks = ParallelTasks(self.app.parallel)
else:
for now, just execute them serially

## Builder.build#call:self.write {lead}
write all "normal" documents (or everything for some builders)

## Builder.build#call:self.finish {lead}
finish (write static files etc.)

## Builder.build#call:self.finish_tasks.join {lead}
wait for all tasks

## Builder.read {doc}
(Re-)read all files new or changed since last update.

        Store all environment docnames in the canonical format (ie using SEP as
        a separator in place of os.path.sep).
        

## Builder.read#for:docs in self.events.emit('env-get-outdated', self.env, added, changed, removed) {lead}
allow user intervention as well

## Builder.read#if:added or removed {lead}
if files were added or removed, all documents with globbed toctrees
must be reread

## Builder.read#if:added or removed/call:changed.update {lead}
... but not those that already were removed

## Builder.read#if:updated {trail}
explain the change iff build config status was not ok

## Builder.read#for:docname in removed {lead}
clear all files no longer present

## Builder.read#assign:docnames {lead}
read all new and changed files

## Builder.read#call:self.events.emit {lead}
allow changing and reordering the list of docs to read

## Builder.read#if:parallel_available and len(docnames) > 5 and self.app.parallel > 1 {lead}
check if we should do parallel or serial read

## Builder.read#assign:self.env.config_status {lead}
workaround: marked as okay to call builder.read() twice in same process

## Builder._read_serial#for:docname in status_iterator(docnames, __('reading sources... '), "purple", len(docnames), self.app.verbosity)/call:self.events.emit {lead}
remove all inventory entries for that file

## Builder._read_parallel#assign:progress {lead}
create a status_iterator to step progressbar after reading a document
(see: ``merge()`` function)

## Builder._read_parallel#for:docname in docnames {lead}
clear all outdated docs at once

## Builder._read_parallel.read_process#return {lead}
allow pickling self to send it back

## Builder._read_parallel#call:tasks.join {lead}
make sure all threads have finished

## Builder.read_doc {doc}
Parse a file and add/update inventory entries for the doctree.

## Builder.read_doc#assign:docutilsconf {lead}
Add confdir/docutils.conf to dependencies list if exists

## Builder.read_doc#assign:publisher.settings.record_dependencies {lead}
record_dependencies is mutable even though it is in settings,
explicitly re-initialise for each document

## Builder.read_doc#with:sphinx_domains(self.env), rst.default_role(docname, self.config.default_role)/call:codecs.register_error {lead}
set up error_handler for the target document

## Builder.read_doc#assign:self.env.all_docs[docname] {lead}
store time of reading, for outdated files detection

## Builder.read_doc#call:self.env.temp_data.clear {lead}
cleanup

## Builder.write_doctree {doc}
Write the doctree to a file.

## Builder.write_doctree#assign:doctree.reporter {lead}
make it picklable

## Builder.write_doctree#assign:doctree.settings {lead}
Create a copy of settings object before modification because it is
shared with other documents.

## Builder.write_doctree#if:_cache {lead}
When Sphinx is running in parallel mode, ``write_doctree()`` is invoked
in the context of a process worker, and thus it does not make sense to
pickle the doctree and send it to the main process

## Builder.write#if:build_docnames is None or build_docnames == ['__all__']/assign:build_docnames {lead}
build_all

## Builder.write#if:method == 'update'/assign:docnames {lead}
build updated ones as well

## Builder.write#for:docname in list(docnames) {lead}
add all toctree-containing files that may have changed

## Builder.write#if:self.parallel_ok/call:self._write_parallel {lead}
number of subprocesses is parallel-1 because the main process
is busy loading doctrees and doing write_doc_serialized()

## Builder._write_parallel#assign:firstname, docnames {lead}
warm up caches/compile templates using the first document

## Builder._write_parallel#assign:progress {lead}
create a status_iterator to step progressbar after writing a document
(see: ``on_chunk_done()`` function)

## Builder._write_parallel#call:tasks.join {lead}
make sure all threads have finished

## Builder.prepare_writing {doc}
A place where you can add logic before :meth:`write_doc` is run

## Builder.copy_assets {doc}
Where assets (images, static files, etc) are copied before writing

## Builder.write_doc {doc}
Where you actually write something to the filesystem.

## Builder.write_doc_serialized {doc}
Handle parts of write_doc that must be called in the main process
        if parallel build is active.
        

## Builder.finish {doc}
Finish the building process.

        The default implementation does nothing.
        

## Builder.cleanup {doc}
Cleanup any resources.

        The default implementation does nothing.
        

## Builder.get_builder_config {doc}
Return a builder specific option.

        This method allows customization of common builder settings by
        inserting the name of the current builder in the option key.
        If the key does not exist, use default as builder name.
        

## Builder.get_builder_config#try {lead}
At the moment, only XXX_use_index is looked up this way.
Every new builder variant must be registered in Config.config_values.
