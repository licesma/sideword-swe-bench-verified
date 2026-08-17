---
style: plain
---

## <module> {doc}
The image collector for sphinx.environment.

## ImageCollector {doc}
Image files collector for sphinx.environment.

## ImageCollector.process_doc {doc}
Process and rewrite image URIs.

## ImageCollector.process_doc#for:node in doctree.findall(nodes.image)/assign:candidates {lead}
Map the mimetype to the corresponding image.  The writer may
choose the best image from these candidates.  The special key * is
set if there is only single candidate to be used by a writer.
The special key ? is set for nonlocal URIs.

## ImageCollector.process_doc#for:node in doctree.findall(nodes.image)/if:imguri.endswith(os.extsep + '*')/assign:rel_imgpath, full_imgpath {lead}
Update `node['uri']` to a relative path from srcdir
from a relative path from current document.

## ImageCollector.process_doc#for:node in doctree.findall(nodes.image)/if:imguri.endswith(os.extsep + '*')/assign:i18n_imguri {lead}
Search language-specific figures at first

## ImageCollector.process_doc#for:node in doctree.findall(nodes.image)/if:imguri.endswith(os.extsep + '*')/else/assign:imguri {lead}
substitute imguri by figure_language_filename
(ex. foo.png -> foo.en.png)

## ImageCollector.process_doc#for:node in doctree.findall(nodes.image)/if:imguri.endswith(os.extsep + '*')/else/assign:node['uri'], _ {lead}
Update `node['uri']` to a relative path from srcdir
from a relative path from current document.

## ImageCollector.process_doc#for:node in doctree.findall(nodes.image)/for:imgpath in candidates.values() {lead}
map image paths to unique image names (so that they can be put
into a single directory)

## ImageCollector.collect_candidates#for:key, files in globbed.items()/assign:candidates[key]/arg:files {trail}
select by similarity

## DownloadFileCollector {doc}
Download files collector for sphinx.environment.

## DownloadFileCollector.process_doc {doc}
Process downloadable file paths. 
