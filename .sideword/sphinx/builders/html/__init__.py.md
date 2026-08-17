---
style: plain
---

## <module> {doc}
Several HTML builders.

## INVENTORY_FILENAME {lead}
: the filename for the inventory of objects

## DOMAIN_INDEX_TYPE#item:str {lead}
Index name (e.g. py-modindex)

## DOMAIN_INDEX_TYPE#item:Type[Index] {lead}
Index class

## DOMAIN_INDEX_TYPE#item:List[Tuple[str, List[IndexEntry]]] {lead}
list of (heading string, list of index entries) pairs.

## DOMAIN_INDEX_TYPE#item:bool {lead}
whether sub-entries should start collapsed

## get_stable_hash {doc}

    Return a stable hash for a Python data structure.  We can't just use
    the md5 of str(obj) since for example dictionary items are enumerated
    in unpredictable order due to hash randomization in newer Pythons.
    

## convert_locale_to_language_tag {doc}
Convert a locale string to a language tag (ex. en_US -> en-US).

    refs: BCP 47 (:rfc:`5646`)
    

## Stylesheet {doc}
A metadata of stylesheet.

    To keep compatibility with old themes, an instance of stylesheet behaves as
    its filename (str).
    

## Stylesheet.__new__#if:args {trail}
old style arguments (rel, title)

## JavaScript {doc}
A metadata of javascript file.

    To keep compatibility with old themes, an instance of javascript behaves as
    its filename (str).
    

## BuildInfo {doc}
buildinfo file manipulator.

    HTMLBuilder and its family are storing their own envdata to ``.buildinfo``.
    This class is a manipulator for the file.
    

## StandaloneHTMLBuilder {doc}

    Builds standalone HTML docs.
    

## StandaloneHTMLBuilder.link_suffix {trail}
defaults to matching out_suffix

## StandaloneHTMLBuilder.html_scaled_image_link {lead}
create links to original images from images [True/False]

## StandaloneHTMLBuilder.embedded {trail}
for things like HTML help or Qt help: suppresses sidebar

## StandaloneHTMLBuilder.search {trail}
for things like HTML help and Apple help: suppress search

## StandaloneHTMLBuilder.download_support {trail}
enable download role

## StandaloneHTMLBuilder.css_files {lead}
CSS files

## StandaloneHTMLBuilder.script_files {lead}
JS files

## StandaloneHTMLBuilder.__init__#assign:reader {lead}
Cached Publisher for writing doctrees to HTML

## StandaloneHTMLBuilder.imagedir {lead}
basename of images directory

## StandaloneHTMLBuilder.secnumbers {lead}
section numbers for headings in the currently visited document

## StandaloneHTMLBuilder.current_docname {lead}
currently written docname

## StandaloneHTMLBuilder.init_highlighter#if:self.config.pygments_style is not None {lead}
determine Pygments style and create the highlighter

## StandaloneHTMLBuilder.init_css_files#for:filename, attrs in self.get_builder_config('css_files', 'html')/call:attrs.setdefault/arg:'priority' {trail}
User's CSSs are loaded after extensions'

## StandaloneHTMLBuilder.init_js_files#for:filename, attrs in self.get_builder_config('js_files', 'html')/call:attrs.setdefault/arg:'priority' {trail}
User's JSs are loaded after extensions'

## StandaloneHTMLBuilder.math_renderer_name#if:name is not None/return {lead}
use given name

## StandaloneHTMLBuilder.math_renderer_name#if:name is not None/else/assign:renderers {lead}
not given: choose a math_renderer from registered ones as possible

## StandaloneHTMLBuilder.math_renderer_name#if:name is not None/else/if:len(renderers) == 1/return {lead}
only default math_renderer (mathjax) is registered

## StandaloneHTMLBuilder.math_renderer_name#if:name is not None/else/if:len(renderers) == 1/elif:len(renderers) == 2/call:renderers.remove {lead}
default and another math_renderer are registered; prior the another

## StandaloneHTMLBuilder.math_renderer_name#if:name is not None/else/if:len(renderers) == 1/else/return {lead}
many math_renderers are registered. can't choose automatically!

## StandaloneHTMLBuilder.get_outdated_docs#try/except:OSError/pass {lead}
ignore errors on reading

## StandaloneHTMLBuilder.get_outdated_docs#for:docname in self.env.found_docs/try~2/except:OSError/pass {lead}
source doesn't exist anymore

## StandaloneHTMLBuilder.render_partial {doc}
Utility: Render a lone doctree node.

## StandaloneHTMLBuilder.indexer {lead}
create the search indexer

## StandaloneHTMLBuilder.docsettings {lead}
DeprecationWarning: The frontend.OptionParser class will be replaced
by a subclass of argparse.ArgumentParser in Docutils 0.21 or later.

## StandaloneHTMLBuilder.prepare_writing#assign:self.domain_indices {lead}
determine the additional indices to include

## StandaloneHTMLBuilder.prepare_writing#assign:indices_config {lead}
html_domain_indices can be False/True or a list of index names

## StandaloneHTMLBuilder.prepare_writing#assign:lufmt {lead}
format the "last updated on" string, only once is enough since it
typically doesn't include the time of day

## StandaloneHTMLBuilder.prepare_writing#assign:logo {lead}
If the logo or favicon are urls, keep them as-is, otherwise
strip the relative path as the files will be copied into _static.

## StandaloneHTMLBuilder.prepare_writing#for:indexname, indexcls, _content, _collapse in self.domain_indices/if:indexcls.shortname {lead}
if it has a short name

## StandaloneHTMLBuilder._script_files {lead}
back up script_files and css_files to allow adding JS/CSS files to a specific page.

## StandaloneHTMLBuilder.get_doc_context {doc}
Collect items for the template context of a page.

## StandaloneHTMLBuilder.get_doc_context#assign:prev {lead}
find out relations

## StandaloneHTMLBuilder.get_doc_context#if:related and related[1]/try/except:KeyError/assign:prev {lead}
the relation is (somehow) not in the TOC tree, handle
that gracefully

## StandaloneHTMLBuilder.get_doc_context#if:parents/call:parents.pop {lead}
remove link to the master file; we have a generic
"back to index" link already

## StandaloneHTMLBuilder.get_doc_context#assign:title_node {lead}
title rendered as HTML

## StandaloneHTMLBuilder.get_doc_context#assign:source_suffix {lead}
Suffix for the document

## StandaloneHTMLBuilder.get_doc_context#if:self.config.html_copy_source {lead}
the name for the copied source

## StandaloneHTMLBuilder.get_doc_context#assign:meta {lead}
metadata for the document

## StandaloneHTMLBuilder.get_doc_context#assign:self_toc {lead}
local TOC and global TOC tree

## StandaloneHTMLBuilder.get_doc_context#return/key:display_toc {lead}
only display a TOC if there's more than one item to show

## StandaloneHTMLBuilder.finish#call:self.handle_finish {lead}
dump the search index

## StandaloneHTMLBuilder.gen_indices#if:self.use_index {lead}
the global general index

## StandaloneHTMLBuilder.gen_indices#call:self.write_domain_indices {lead}
the global domain-specific indices

## StandaloneHTMLBuilder.gen_pages_from_extensions#for:pagelist in self.events.emit('html-collect-pages') {lead}
pages from extensions

## StandaloneHTMLBuilder.gen_additional_pages#for:pagename, template in self.config.html_additional_pages.items() {lead}
additional pages from conf.py

## StandaloneHTMLBuilder.gen_additional_pages#if:self.search {lead}
the search page

## StandaloneHTMLBuilder.gen_additional_pages#if:self.config.html_use_opensearch and self.search {lead}
the opensearch xml file

## StandaloneHTMLBuilder.write_genindex#assign:genindex {lead}
the total count of lines for each index letter, used to distribute
the entries into two columns

## StandaloneHTMLBuilder.copy_download_files#if:self.env.dlfiles {lead}
copy downloadable files

## StandaloneHTMLBuilder.create_pygments_style_file {doc}
create a style file for pygments.

## StandaloneHTMLBuilder.copy_translation_js {doc}
Copy a JavaScript file for translations.

## StandaloneHTMLBuilder.copy_stemmer_js {doc}
Copy a JavaScript file for stemmer.

## StandaloneHTMLBuilder.copy_static_files#try/with:progress_message(__('copying static files'))/assign:context {lead}
prepare context for templates

## StandaloneHTMLBuilder.copy_extra_files {doc}
copy html_extra_path files.

## StandaloneHTMLBuilder.cleanup#if:self.theme {lead}
clean up theme stuff

## StandaloneHTMLBuilder.post_process_images {doc}
Pick the best candidate for an image and link down-scaled images to
        their high res version.
        

## StandaloneHTMLBuilder.post_process_images#if:self.config.html_scaled_image_link and self.html_scaled_image_link/for:node in doctree.findall(nodes.image)/if:not any((key in node) for key in ['scale', 'width', 'height'])/continue {lead}
resizing options are not given. scaled image link is available
only for resized images.

## StandaloneHTMLBuilder.post_process_images#if:self.config.html_scaled_image_link and self.html_scaled_image_link/for:node in doctree.findall(nodes.image)/if:isinstance(node.parent, nodes.reference)/continue {lead}
A image having hyperlink target

## StandaloneHTMLBuilder.post_process_images#if:self.config.html_scaled_image_link and self.html_scaled_image_link/for:node in doctree.findall(nodes.image)/if:'no-scaled-link' in node['classes']/continue {lead}
scaled image link is disabled for this node

## StandaloneHTMLBuilder.load_indexer#call:self.indexer.prune {lead}
delete all entries for files that will be rebuilt

## StandaloneHTMLBuilder.index_page#if:self.indexer is not None and title {lead}
only index pages with title

## StandaloneHTMLBuilder.add_sidebars#if:self.theme.name == 'alabaster' {lead}
default sidebars settings for selected theme

## StandaloneHTMLBuilder.add_sidebars#if:self.theme.name == 'alabaster'/try {lead}
provide default settings for alabaster (for compatibility)
Note: this will be removed before Sphinx-2.0

## StandaloneHTMLBuilder.add_sidebars#if:self.theme.name == 'alabaster'/try/assign:theme_default_sidebars {lead}
get default sidebars settings from alabaster (if defined)

## StandaloneHTMLBuilder.add_sidebars#if:self.theme.name == 'alabaster'/try/except:Exception/assign:sidebars {lead}
fallback to better default settings

## StandaloneHTMLBuilder.add_sidebars#assign:html_sidebars {lead}
user sidebar settings

## StandaloneHTMLBuilder.add_sidebars#for:pattern, patsidebars in html_sidebars.items()/if:patmatch(pagename, pattern)/if:matched/if:has_wildcard(pattern)/if:has_wildcard(matched) {lead}
warn if both patterns contain wildcards

## StandaloneHTMLBuilder.add_sidebars#for:pattern, patsidebars in html_sidebars.items()/if:patmatch(pagename, pattern)/if:matched/if:has_wildcard(pattern)/continue {lead}
else the already matched pattern is more specific
than the present one, because it contains no wildcard

## StandaloneHTMLBuilder.add_sidebars#if:sidebars is None/pass {lead}
keep defaults

## StandaloneHTMLBuilder.get_target_uri {lead}
--------- these are overwritten by the serialization builder

## StandaloneHTMLBuilder.handle_page#assign:ctx['pagename'] {lead}
current_page_name is backwards compatibility

## StandaloneHTMLBuilder.handle_page#assign:default_baseuri~2 {lead}
in the singlehtml builder, default_baseuri still contains an #anchor
part, which relative_uri doesn't really like...

## StandaloneHTMLBuilder.handle_page.pathto#if:resource and '://' in otheruri/return {lead}
allow non-local resources given by scheme

## StandaloneHTMLBuilder.handle_page#assign:self.script_files[:] {lead}
revert script_files and css_files

## StandaloneHTMLBuilder.handle_page#try~1 {lead}
sort JS/CSS before rendering HTML

## StandaloneHTMLBuilder.handle_page#try~1/assign:ctx['script_files'] {lead}
Convert script_files to list to support non-list script_files (refs: #8889)

## StandaloneHTMLBuilder.handle_page#try~1/except:AttributeError/pass {lead}
Skip sorting if users modifies script_files directly (maybe via `html_context`).
refs: #8885

Note: priority sorting feature will not work in this case.

## StandaloneHTMLBuilder.handle_page#call:ensuredir {lead}
outfilename's path is in general different from self.outdir

## StandaloneHTMLBuilder.handle_page#if:self.copysource and ctx.get('sourcename')/assign:source_name {lead}
copy the source file for the "show source" link

## StandaloneHTMLBuilder.dump_search_index#with:progress_message(__('dumping search index in %s') % self.indexer.label())/if:self.indexer_dumps_unicode {lead}
first write to a temporary file, so that if dumping fails,
the existing index won't be overwritten

## convert_html_css_files {doc}
This converts string styled html_css_files to tuple styled one.

## convert_html_js_files {doc}
This converts string styled html_js_files to tuple styled one.

## setup_css_tag_helper {doc}
Set up css_tag() template helper.

    .. note:: This set up function is added to keep compatibility with webhelper.
    

## setup_js_tag_helper {doc}
Set up js_tag() template helper.

    .. note:: This set up function is added to keep compatibility with webhelper.
    

## setup_js_tag_helper.js_tag#if:isinstance(js, JavaScript)/else/call:attrs.append {lead}
str value (old styled)

## _file_checksum#if:'://' in filename {lead}
Don't generate checksums for HTTP URIs

## _file_checksum#try/with:open(path.join(outdir, filename), encoding='utf-8') {lead}
Ensure universal newline mode is used to avoid checksum differences

## setup_resource_paths {doc}
Set up relative resource paths.

## setup_resource_paths#assign:favicon_url {lead}
favicon_url

## setup_resource_paths#assign:logo_url {lead}
logo_url

## validate_html_extra_path {doc}
Check html_extra_paths setting.

## validate_html_static_path {doc}
Check html_static_paths setting.

## validate_html_logo {doc}
Check html_logo setting.

## validate_html_favicon {doc}
Check html_favicon setting.

## error_on_html_4 {doc}
Error on HTML 4.

## setup#call:app.add_builder {lead}
builders

## setup#call:app.add_config_value~1 {lead}
config values

## setup#call:app.add_event~1 {lead}
events

## setup#call:app.connect~1 {lead}
event handlers

## setup#call:app.setup_extension~1 {lead}
load default math renderer

## setup#call:app.setup_extension~2 {lead}
load transforms for HTML builder
