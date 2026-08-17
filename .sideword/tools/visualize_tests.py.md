---
style: plain
---

## <module> {lead}

This builds a html page of all images from the image comparison tests
and opens that page in the browser.

  $ python tools/visualize_tests.py


## run {doc}

    Build a website for visual comparison
    

## run#for:subdir in sorted(_subdirs)/if:subdir == "test_compare_images"/continue {lead}
These are the images which test the image comparison functions.

## run#for:subdir in sorted(_subdirs)/for:file in os.listdir(os.path.join(image_dir, subdir))/if:"-failed-diff" in fn {lead}
Always use / for URLs.

## run#for:subdir in sorted(_subdirs)/for:name, test in sorted(pictures.items())/if:'f' in test/assign:status {lead}
A real failure in the image generation, resulting in
different images.

## run#for:subdir in sorted(_subdirs)/for:name, test in sorted(pictures.items())/if:'f' in test/elif:'c' not in test/assign:status {lead}
A failure in the test, resulting in no current image
