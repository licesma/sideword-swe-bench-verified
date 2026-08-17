---
style: plain
---

## <module> {doc}

    sphinx.builders._epub_base
    ~~~~~~~~~~~~~~~~~~~~~~~~~~

    Base class of epub2/epub3 builders.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.


## COVERPAGE_NAME {lead}
(Fragment) templates from which the metainfo files content.opf and
toc.ncx are created.
This template section also defines strings that are embedded in the html
output but that may be customized by (re-)setting module attributes,
e.g. from conf.py.

## GUIDE_TITLES {lead}
XXX These strings should be localized according to epub_language

## REFURI_RE {lead}
Regular expression to match colons only in local fragment identifiers.
If the URI contains a colon before the #,
it is an external link that should not change.

## EpubBuilder {lead}
The epub publisher

## EpubBuilder {doc}

    Builder that outputs epub files.

    It creates the metainfo files container.opf, toc.ncx, mimetype, and
    META-INF/container.xml.  Afterwards, all necessary files are zipped to an
    epub file.
    

## EpubBuilder.copysource {lead}
don't copy the reST source

## EpubBuilder.add_permalinks {lead}
don't add links

## EpubBuilder.allow_sharp_as_current_path {lead}
don't use # as current path. ePub check reject it.

## EpubBuilder.embedded {lead}
don't add sidebar etc.

## EpubBuilder.download_support {lead}
disable download role

## EpubBuilder.html_scaled_image_link {lead}
dont' create links to original images from images

## EpubBuilder.search {lead}
don't generate search index or include search page

## EpubBuilder.out_suffix {lead}
the output files for epub must be .html only

## EpubBuilder.make_id {lead}
generic support functions

## EpubBuilder.make_id#assign:id {lead}
id_cache is intentionally mutable

## EpubBuilder.make_id {doc}
Return a unique id for name.

## EpubBuilder.esc {doc}
Replace all characters not allowed in text an attribute values.

## EpubBuilder.get_refnodes {doc}
Collect section titles, their depth in the toc and the refuri.

## EpubBuilder.get_refnodes#if:isinstance(doctree, nodes.reference) and doctree.get('refuri') {lead}
XXX: is there a better way than checking the attribute
toctree-l[1-8] on the parent node?

## EpubBuilder.get_refnodes#if:isinstance(doctree, nodes.reference) and doctree.get('refuri')/for:level in range(8, 0, -1) {trail}
or range(1, 8)?

## EpubBuilder.get_toc {doc}
Get the total table of contents, containing the master_doc
        and pre and post files not managed by sphinx.
        

## EpubBuilder.get_toc#if:master_dir/assign:master_dir {trail}
XXX or os.sep?

## EpubBuilder.toc_add_files {doc}
Add the master_doc, pre and post files to a list of refnodes.
        

## EpubBuilder.fix_fragment {doc}
Return a href/id attribute with colons replaced by hyphens.

## EpubBuilder.fix_ids {doc}
Replace colons with hyphens in href and id attributes.

        Some readers crash because they interpret the part as a
        transport protocol specification.
        

## EpubBuilder.fix_ids.update_node_id {doc}
Update IDs of given *node*.

## EpubBuilder.add_visible_links {doc}
Add visible link targets for external links

## EpubBuilder.add_visible_links.make_footnote_ref {doc}
Create a footnote_reference node with children

## EpubBuilder.add_visible_links.make_footnote {doc}
Create a footnote node with children

## EpubBuilder.add_visible_links.footnote_spot {doc}
Find or create a spot to place footnotes.

            The function returns the tuple (parent, index).

## EpubBuilder.add_visible_links.footnote_spot#assign:fns {lead}
The code uses the following heuristic:
a) place them after the last existing footnote
b) place them after an (empty) Footnotes rubric
c) create an empty Footnotes rubric at the end of the document

## EpubBuilder.write_doc {doc}
Write one document file.

        This method is overwritten in order to fix fragment identifiers
        and to add visible external links.
        

## EpubBuilder.fix_genindex {doc}
Fix href attributes for genindex pages.

## EpubBuilder.fix_genindex#for:key, columns in tree {lead}
XXX: modifies tree inline
Logic modeled from themes/basic/genindex.html

## EpubBuilder.is_vector_graphics {doc}
Does the filename extension indicate a vector graphic format?

## EpubBuilder.copy_image_files_pil {doc}
Copy images using Pillow, the Python Imaging Library.
        The method tries to read and write the files with Pillow, converting
        the format and resizing the image if necessary/possible.
        

## EpubBuilder.copy_image_files_pil#for:src in status_iterator(self.images, __('copying images... '), "brown", len(self.images), self.app.verbosity)/if:self.config.epub_fix_images/if:img.mode in ('P',)/assign:img {lead}
See the Pillow documentation for Image.convert()
https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.convert

## EpubBuilder.copy_image_files {doc}
Copy image files to destination directory.
        This overwritten method can use Pillow to convert image files.
        

## EpubBuilder.handle_page {doc}
Create a rendered page.

        This method is overwritten for genindex pages in order to fix href link
        attributes.
        

## EpubBuilder.build_mimetype {doc}
Write the metainfo file mimetype.

## EpubBuilder.build_container {doc}
Write the metainfo file META-INF/container.xml.

## EpubBuilder.content_metadata {doc}
Create a dictionary with all metadata for the content.opf
        file properly escaped.
        

## EpubBuilder.build_content {doc}
Write the metainfo file content.opf It contains bibliographic data,
        a file list and the spine (the reading order).
        

## EpubBuilder.build_content#if:not outdir.endswith(os.sep) {lead}
files

## EpubBuilder.build_content#for:root, dirs, files in os.walk(outdir)/for:fn in sorted(files)/if:ext not in self.media_types/if:ext not in ('.js', '.xml') {lead}
we always have JS and potentially OpenSearch files, don't
always warn about them

## EpubBuilder.build_content#assign:spinefiles {lead}
spine

## EpubBuilder.build_content#for:name in self.files {lead}
add auto generated files

## EpubBuilder.build_content#assign:html_tmpl {lead}
add the optional cover

## EpubBuilder.build_content#call:copy_asset_file {lead}
write the project file

## EpubBuilder.new_navpoint {doc}
Create a new entry in the toc from the node at given level.

## EpubBuilder.new_navpoint#if:incr {lead}
XXX Modifies the node

## EpubBuilder.build_navpoints {doc}
Create the toc navigation structure.

        Subelements of a node are nested inside the navpoint.  For nested nodes
        the parent node is reinserted in the subnav.
        

## EpubBuilder.build_navpoints#for:node in nodes/if:node['level'] == level/elif:node['level'] == level + 1/if:lastnode and self.config.epub_tocdup/call:navstack[-1].children.append {lead}
Insert starting point in subtoc with same playOrder

## EpubBuilder.toc_metadata {doc}
Create a dictionary with all metadata for the toc.ncx file
        properly escaped.
        

## EpubBuilder.build_toc {doc}
Write the metainfo file toc.ncx.

## EpubBuilder.build_toc#if:self.config.epub_tocscope == 'default'/else/assign:refnodes {lead}
'includehidden'

## EpubBuilder.build_epub {doc}
Write the epub file.

        It is a zip file with the mimetype file stored uncompressed as the first
        entry.
        
