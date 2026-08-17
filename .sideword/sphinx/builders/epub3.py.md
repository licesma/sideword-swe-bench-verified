---
style: plain
---

## <module> {doc}
Build epub3 files.

Originally derived from epub.py.


## NavPoint.children {trail}
mypy does not support recursive types

## NavPoint.children {post}
https://github.com/python/mypy/issues/7069

## PAGE_PROGRESSION_DIRECTIONS {lead}
writing modes

## _xml_name_start_char {lead}
https://www.w3.org/TR/REC-xml/#NT-Name

## Epub3Builder {doc}

    Builder that outputs epub3 files.

    It creates the metainfo files content.opf, nav.xhtml, toc.ncx, mimetype,
    and META-INF/container.xml. Afterwards, all necessary files are zipped to
    an epub file.
    

## Epub3Builder.handle_finish {lead}
Finish by building the epub file

## Epub3Builder.handle_finish {doc}
Create the metainfo files and finally the epub.

## Epub3Builder.content_metadata {doc}
Create a dictionary with all metadata for the content.opf
        file properly escaped.
        

## Epub3Builder.build_navlist {doc}
Create the toc navigation structure.

        This method is almost same as build_navpoints method in epub.py.
        This is because the logical navigation structure of epub3 is not
        different from one of epub2.

        The difference from build_navpoints method is templates which are used
        when generating navigation documents.
        

## Epub3Builder.navigation_doc_metadata {doc}
Create a dictionary with all metadata for the nav.xhtml file
        properly escaped.
        

## Epub3Builder.build_navigation_doc {doc}
Write the metainfo file nav.xhtml.

## Epub3Builder.build_navigation_doc#if:self.config.epub_tocscope == 'default'/else/assign:refnodes {lead}
'includehidden'

## Epub3Builder.build_navigation_doc#if:'nav.xhtml' not in self.files {lead}
Add nav.xhtml to epub file

## validate_config_values#if:not app.config.epub_language {lead}
<package> lang attribute, dc:language

## validate_config_values#if:not _XML_NAME_PATTERN.match(app.config.epub_uid) {lead}
<package> unique-identifier attribute

## validate_config_values#if:not app.config.epub_title {lead}
dc:title

## validate_config_values#if:not app.config.epub_author {lead}
dc:creator

## validate_config_values#if:not app.config.epub_contributor {lead}
dc:contributor

## validate_config_values#if:not app.config.epub_description {lead}
dc:description

## validate_config_values#if:not app.config.epub_publisher {lead}
dc:publisher

## validate_config_values#if:not app.config.epub_copyright {lead}
dc:rights

## validate_config_values#if:not app.config.epub_identifier {lead}
dc:identifier

## validate_config_values#if:not app.config.version {lead}
meta ibooks:version

## convert_epub_css_files {doc}
This converts string styled epub_css_files to tuple styled one.

## setup#call:app.add_config_value~1 {lead}
config values

## setup#call:app.add_config_value~2/arg:'epub_version' {trail}
experimental

## setup#call:app.connect~1 {lead}
event handlers
