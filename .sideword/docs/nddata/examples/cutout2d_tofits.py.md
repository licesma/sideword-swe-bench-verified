---
style: plain
---

## <module>#import:astropy.io {lead}
Download an example FITS file, create a 2D cutout, and save it to a
new FITS file, including the updated cutout WCS.

## download_image_save_cutout#assign:filename {lead}
Download the image

## download_image_save_cutout#assign:hdu {lead}
Load the image and the WCS

## download_image_save_cutout#assign:cutout {lead}
Make the cutout, including the WCS

## download_image_save_cutout#assign:hdu.data {lead}
Put the cutout image in the FITS HDU

## download_image_save_cutout#call:hdu.header.update {lead}
Update the FITS header with the cutout WCS

## download_image_save_cutout#assign:cutout_filename {lead}
Write the cutout to a new FITS file
