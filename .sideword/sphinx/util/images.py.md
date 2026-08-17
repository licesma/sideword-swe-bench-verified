---
style: plain
---

## <module> {doc}
Image utility functions for Sphinx.

## get_image_size#try/if:size is None and Image {trail}
fallback to Pillow

## parse_data_uri#assign:mimetype {lead}
data:[<MIME-type>][;charset=<encoding>][;base64],<data>

## parse_data_uri#for:prop in properties.split(';')/if:prop == 'base64'/pass {trail}
skip

## _image_type_from_file#with:open(filename, 'rb')/assign:header/arg:32 {trail}
32 bytes

## _image_type_from_file#if:header.startswith(b'BM') {lead}
Bitmap
https://en.wikipedia.org/wiki/BMP_file_format#Bitmap_file_header

## _image_type_from_file#if:header.startswith((b'GIF87a', b'GIF89a')) {lead}
GIF
https://en.wikipedia.org/wiki/GIF#File_format

## _image_type_from_file#if:header.startswith(b'\xFF\xD8') {lead}
JPEG data
https://en.wikipedia.org/wiki/JPEG_File_Interchange_Format#File_format_structure

## _image_type_from_file#if:header.startswith(b'\x89PNG\r\n\x1A\n') {lead}
Portable Network Graphics
https://en.wikipedia.org/wiki/PNG#File_header

## _image_type_from_file#if:b'<svg' in header.lower() {lead}
Scalable Vector Graphics
https://svgwg.org/svg2-draft/struct.html

## _image_type_from_file#if:header.startswith((b'MM', b'II')) {lead}
TIFF
https://en.wikipedia.org/wiki/TIFF#Byte_order

## _image_type_from_file#if:header.startswith(b'RIFF') and header[8:12] == b'WEBP' {lead}
WebP
https://en.wikipedia.org/wiki/WebP#Technology
