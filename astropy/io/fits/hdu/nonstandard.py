
import gzip
import io

from astropy.io.fits.file import _File
from astropy.io.fits.header import Header, _pad_length
from astropy.io.fits.util import fileobj_name
from astropy.utils import lazyproperty

from .base import NonstandardExtHDU
from .hdulist import HDUList


class FitsHDU(NonstandardExtHDU):

    _extension = "FITS"

    @lazyproperty
    def hdulist(self):
        self._file.seek(self._data_offset)
        fileobj = io.BytesIO()
        fileobj.write(self._file.read(self.size))
        fileobj.seek(0)
        if self._header["COMPRESS"]:
            fileobj = gzip.GzipFile(fileobj=fileobj)
        return HDUList.fromfile(fileobj, mode="readonly")

    @classmethod
    def fromfile(cls, filename, compress=False):
        with HDUList.fromfile(filename) as hdulist:
            return cls.fromhdulist(hdulist, compress=compress)

    @classmethod
    def fromhdulist(cls, hdulist, compress=False):
        fileobj = bs = io.BytesIO()
        if compress:
            if hasattr(hdulist, "_file"):
                name = fileobj_name(hdulist._file)
            else:
                name = None
            fileobj = gzip.GzipFile(name, mode="wb", fileobj=bs)

        hdulist.writeto(fileobj)

        if compress:
            fileobj.close()

        padding = (_pad_length(bs.tell()) * cls._padding_byte).encode("ascii")
        bs.write(padding)

        bs.seek(0)

        cards = [
            ("XTENSION", cls._extension, "FITS extension"),
            ("BITPIX", 8, "array data type"),
            ("NAXIS", 1, "number of array dimensions"),
            ("NAXIS1", len(bs.getvalue()), "Axis length"),
            ("PCOUNT", 0, "number of parameters"),
            ("GCOUNT", 1, "number of groups"),
        ]

        if len(hdulist) > 1:
            for idx, hdu in enumerate(hdulist[1:]):
                cards.append(
                    (
                        "XIND" + str(idx + 1),
                        hdu._header_offset,
                        f"byte offset of extension {idx + 1}",
                    )
                )

        cards.append(("COMPRESS", compress, "Uses gzip compression"))
        header = Header(cards)
        return cls._readfrom_internal(_File(bs), header=header)

    @classmethod
    def match_header(cls, header):
        card = header.cards[0]
        if card.keyword != "XTENSION":
            return False
        xtension = card.value
        if isinstance(xtension, str):
            xtension = xtension.rstrip()
        return xtension == cls._extension


    def _summary(self):
        return (self.name, self.ver, self.__class__.__name__, len(self._header))
