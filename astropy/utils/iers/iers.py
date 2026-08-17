
import re
from datetime import datetime
from urllib.parse import urlparse
from warnings import warn

import erfa
import numpy as np

from astropy import config as _config
from astropy import units as u
from astropy import utils
from astropy.table import MaskedColumn, QTable
from astropy.time import Time, TimeDelta
from astropy.utils.data import (
    clear_download_cache,
    get_pkg_data_filename,
    get_readable_fileobj,
    is_url_in_cache,
)
from astropy.utils.exceptions import AstropyWarning
from astropy.utils.state import ScienceState

__all__ = [
    "Conf",
    "conf",
    "earth_orientation_table",
    "IERS",
    "IERS_B",
    "IERS_A",
    "IERS_Auto",
    "FROM_IERS_B",
    "FROM_IERS_A",
    "FROM_IERS_A_PREDICTION",
    "TIME_BEFORE_IERS_RANGE",
    "TIME_BEYOND_IERS_RANGE",
    "IERS_A_FILE",
    "IERS_A_URL",
    "IERS_A_URL_MIRROR",
    "IERS_A_README",
    "IERS_B_FILE",
    "IERS_B_URL",
    "IERS_B_README",
    "IERSRangeError",
    "IERSStaleWarning",
    "IERSWarning",
    "IERSDegradedAccuracyWarning",
    "LeapSeconds",
    "IERS_LEAP_SECOND_FILE",
    "IERS_LEAP_SECOND_URL",
    "IETF_LEAP_SECOND_URL",
]

IERS_A_FILE = "finals2000A.all"
IERS_A_URL = "https://datacenter.iers.org/data/9/finals2000A.all"
IERS_A_URL_MIRROR = "https://maia.usno.navy.mil/ser7/finals2000A.all"
IERS_A_README = get_pkg_data_filename("data/ReadMe.finals2000A")

IERS_B_FILE = get_pkg_data_filename("data/eopc04.1962-now")
IERS_B_URL = "https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now"
IERS_B_README = get_pkg_data_filename("data/ReadMe.eopc04")

IERS_LEAP_SECOND_FILE = get_pkg_data_filename("data/Leap_Second.dat")
IERS_LEAP_SECOND_URL = "https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat"
IETF_LEAP_SECOND_URL = "https://www.ietf.org/timezones/data/leap-seconds.list"

FROM_IERS_B = 0
FROM_IERS_A = 1
FROM_IERS_A_PREDICTION = 2
TIME_BEFORE_IERS_RANGE = -1
TIME_BEYOND_IERS_RANGE = -2

MJD_ZERO = 2400000.5

INTERPOLATE_ERROR = """\
interpolating from IERS_Auto using predictive values that are more
than {0} days old.

Normally you should not see this error because this class
automatically downloads the latest IERS-A table.  Perhaps you are
offline?  If you understand what you are doing then this error can be
suppressed by setting the auto_max_age configuration variable to
``None``:

  from astropy.utils.iers import conf
  conf.auto_max_age = None
"""

MONTH_ABBR = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]


class IERSWarning(AstropyWarning):
    pass


class IERSDegradedAccuracyWarning(AstropyWarning):
    pass


class IERSStaleWarning(IERSWarning):
    pass


def download_file(*args, **kwargs):
    kwargs.setdefault(
        "http_headers",
        {
            "User-Agent": "astropy/iers",
            "Accept": "*/*",
        },
    )

    with utils.data.conf.set_temp("remote_timeout", conf.remote_timeout):
        return utils.data.download_file(*args, **kwargs)


def _none_to_float(value):
    return value if value is not None else np.finfo(float).max


class Conf(_config.ConfigNamespace):

    auto_download = _config.ConfigItem(
        True,
        "Enable auto-downloading of the latest IERS data.  If set to False "
        "then the local IERS-B file will be used by default (even if the "
        "full IERS file with predictions was already downloaded and cached). "
        "This parameter also controls whether internet resources will be "
        "queried to update the leap second table if the installed version is "
        "out of date. Default is True.",
    )
    auto_max_age = _config.ConfigItem(
        30.0,
        "Maximum age (days) of predictive data before auto-downloading. "
        'See "Auto refresh behavior" in astropy.utils.iers documentation for details. '
        "Default is 30.",
    )
    iers_auto_url = _config.ConfigItem(
        IERS_A_URL, "URL for auto-downloading IERS file data."
    )
    iers_auto_url_mirror = _config.ConfigItem(
        IERS_A_URL_MIRROR, "Mirror URL for auto-downloading IERS file data."
    )
    remote_timeout = _config.ConfigItem(
        10.0, "Remote timeout downloading IERS file data (seconds)."
    )
    iers_degraded_accuracy = _config.ConfigItem(
        ["error", "warn", "ignore"],
        "IERS behavior if the range of available IERS data does not "
        "cover the times when converting time scales, potentially leading "
        "to degraded accuracy.",
    )
    system_leap_second_file = _config.ConfigItem("", "System file with leap seconds.")
    iers_leap_second_auto_url = _config.ConfigItem(
        IERS_LEAP_SECOND_URL, "URL for auto-downloading leap seconds."
    )
    ietf_leap_second_auto_url = _config.ConfigItem(
        IETF_LEAP_SECOND_URL, "Alternate URL for auto-downloading leap seconds."
    )


conf = Conf()


class IERSRangeError(IndexError):
    pass


class IERS(QTable):

    iers_table = None
    """Cached table, returned if ``open`` is called without arguments."""

    @classmethod
    def open(cls, file=None, cache=False, **kwargs):
        if file is not None or cls.iers_table is None:
            if file is not None:
                if urlparse(file).netloc:
                    kwargs.update(file=download_file(file, cache=cache))
                else:
                    kwargs.update(file=file)

            if cls is IERS:
                cls.iers_table = IERS_B.read(**kwargs)
            else:
                cls.iers_table = cls.read(**kwargs)
        return cls.iers_table

    @classmethod
    def close(cls):
        cls.iers_table = None

    def mjd_utc(self, jd1, jd2=0.0):
        try:
            jd1, jd2 = jd1.utc.jd1, jd1.utc.jd2
        except Exception:
            pass

        mjd = np.floor(jd1 - MJD_ZERO + jd2)
        utc = jd1 - (MJD_ZERO + mjd) + jd2
        return mjd, utc

    def ut1_utc(self, jd1, jd2=0.0, return_status=False):
        return self._interpolate(
            jd1, jd2, ["UT1_UTC"], self.ut1_utc_source if return_status else None
        )

    def dcip_xy(self, jd1, jd2=0.0, return_status=False):
        return self._interpolate(
            jd1,
            jd2,
            ["dX_2000A", "dY_2000A"],
            self.dcip_source if return_status else None,
        )

    def pm_xy(self, jd1, jd2=0.0, return_status=False):
        return self._interpolate(
            jd1, jd2, ["PM_x", "PM_y"], self.pm_source if return_status else None
        )

    def _check_interpolate_indices(self, indices_orig, indices_clipped, max_input_mjd):
        if np.any(indices_orig != indices_clipped):
            if conf.iers_degraded_accuracy == "error":
                msg = (
                    "(some) times are outside of range covered by IERS table. Cannot"
                    " convert with full accuracy. To allow conversion with degraded"
                    " accuracy set astropy.utils.iers.conf.iers_degraded_accuracy to"
                    ' "warn" or "silent". For more information about setting this'
                    " configuration parameter or controlling its value globally, see"
                    " the Astropy configuration system documentation"
                    " https://docs.astropy.org/en/stable/config/index.html."
                )
                raise IERSRangeError(msg)
            elif conf.iers_degraded_accuracy == "warn":
                msg = (
                    "(some) times are outside of range covered by IERS table, "
                    "accuracy is degraded."
                )
                warn(msg, IERSDegradedAccuracyWarning)

    def _interpolate(self, jd1, jd2, columns, source=None):
        mjd, utc = self.mjd_utc(jd1, jd2)
        is_scalar = not hasattr(mjd, "__array__") or mjd.ndim == 0
        if is_scalar:
            mjd = np.array([mjd])
            utc = np.array([utc])
        elif mjd.size == 0:
            return np.array([])

        self._refresh_table_as_needed(mjd)

        i = np.searchsorted(self["MJD"].value, mjd, side="right")

        i1 = np.clip(i, 1, len(self) - 1)
        i0 = i1 - 1
        mjd_0, mjd_1 = self["MJD"][i0].value, self["MJD"][i1].value
        results = []
        for column in columns:
            val_0, val_1 = self[column][i0], self[column][i1]
            d_val = val_1 - val_0
            if column == "UT1_UTC":
                d_val -= d_val.round()
            val = val_0 + (mjd - mjd_0 + utc) / (mjd_1 - mjd_0) * d_val

            val[i == 0] = self[column][0]
            val[i == len(self)] = self[column][-1]

            if is_scalar:
                val = val[0]

            results.append(val)

        if source:
            status = source(i1)
            status[i == 0] = TIME_BEFORE_IERS_RANGE
            status[i == len(self)] = TIME_BEYOND_IERS_RANGE
            if is_scalar:
                status = status[0]
            results.append(status)
            return results
        else:
            self._check_interpolate_indices(i1, i, np.max(mjd))
            return results[0] if len(results) == 1 else results

    def _refresh_table_as_needed(self, mjd):
        pass

    def ut1_utc_source(self, i):
        return np.zeros_like(i)

    def dcip_source(self, i):
        return np.zeros_like(i)

    def pm_source(self, i):
        return np.zeros_like(i)

    @property
    def time_now(self):
        try:
            return self._time_now
        except Exception:
            return Time.now()

    def _convert_col_for_table(self, col):
        if getattr(col, "unit", None) is not None and isinstance(col, MaskedColumn):
            col = col.filled(np.nan)

        return super()._convert_col_for_table(col)


class IERS_A(IERS):

    iers_table = None

    @classmethod
    def _combine_a_b_columns(cls, iers_a):
        table = iers_a[np.isfinite(iers_a["UT1_UTC_A"]) & (iers_a["PolPMFlag_A"] != "")]

        table = cls._substitute_iers_b(table)

        b_bad = np.isnan(table["UT1_UTC_B"])
        table["UT1_UTC"] = np.where(b_bad, table["UT1_UTC_A"], table["UT1_UTC_B"])
        table["UT1Flag"] = np.where(b_bad, table["UT1Flag_A"], "B")
        b_bad = np.isnan(table["PM_X_B"]) | np.isnan(table["PM_Y_B"])
        table["PM_x"] = np.where(b_bad, table["PM_x_A"], table["PM_X_B"])
        table["PM_y"] = np.where(b_bad, table["PM_y_A"], table["PM_Y_B"])
        table["PolPMFlag"] = np.where(b_bad, table["PolPMFlag_A"], "B")

        b_bad = np.isnan(table["dX_2000A_B"]) | np.isnan(table["dY_2000A_B"])
        table["dX_2000A"] = np.where(b_bad, table["dX_2000A_A"], table["dX_2000A_B"])
        table["dY_2000A"] = np.where(b_bad, table["dY_2000A_A"], table["dY_2000A_B"])
        table["NutFlag"] = np.where(b_bad, table["NutFlag_A"], "B")

        p_index = min(
            np.searchsorted(table["UT1Flag_A"], "P"),
            np.searchsorted(table["PolPMFlag_A"], "P"),
        )
        table.meta["predictive_index"] = p_index
        table.meta["predictive_mjd"] = table["MJD"][p_index].value

        return table

    @classmethod
    def _substitute_iers_b(cls, table):
        return table

    @classmethod
    def read(cls, file=None, readme=None):
        if file is None:
            file = IERS_A_FILE
        if readme is None:
            readme = IERS_A_README

        iers_a = super().read(file, format="cds", readme=readme)

        table = cls._combine_a_b_columns(iers_a)
        table.meta["data_path"] = file
        table.meta["readme_path"] = readme

        return table

    def ut1_utc_source(self, i):
        ut1flag = self["UT1Flag"][i]
        source = np.ones_like(i) * FROM_IERS_B
        source[ut1flag == "I"] = FROM_IERS_A
        source[ut1flag == "P"] = FROM_IERS_A_PREDICTION
        return source

    def dcip_source(self, i):
        nutflag = self["NutFlag"][i]
        source = np.ones_like(i) * FROM_IERS_B
        source[nutflag == "I"] = FROM_IERS_A
        source[nutflag == "P"] = FROM_IERS_A_PREDICTION
        return source

    def pm_source(self, i):
        pmflag = self["PolPMFlag"][i]
        source = np.ones_like(i) * FROM_IERS_B
        source[pmflag == "I"] = FROM_IERS_A
        source[pmflag == "P"] = FROM_IERS_A_PREDICTION
        return source


class IERS_B(IERS):

    iers_table = None

    @classmethod
    def read(cls, file=None, readme=None, data_start=6):
        """Read IERS-B table from a eopc04.* file provided by IERS.

        Parameters
        ----------
        file : str
            full path to ascii file holding IERS-B data.
            Defaults to package version, ``iers.IERS_B_FILE``.
        readme : str
            full path to ascii file holding CDS-style readme.
            Defaults to package version, ``iers.IERS_B_README``.
        data_start : int
            Starting row. Default is 6, appropriate for standard IERS files.

        Returns
        -------
        ``IERS_B`` class instance

        Notes
        -----
        To read a pre-2023 style IERS B file (usually named something like
        ``eopc04_IAU2000.62-now``), do something like this example with an
        excerpt that is used for testing::

            >>> from astropy.utils.iers import IERS_B
            >>> from astropy.utils.data import get_pkg_data_filename
            >>> old_style_file = get_pkg_data_filename(
            ...     "tests/data/iers_b_old_style_excerpt",
            ...     package="astropy.utils.iers")
            >>> iers_b = IERS_B.read(
            ...     old_style_file,
            ...     readme=get_pkg_data_filename("data/ReadMe.eopc04_IAU2000",
            ...                                  package="astropy.utils.iers"),
            ...     data_start=14)

        """
        if file is None:
            file = IERS_B_FILE
        if readme is None:
            readme = IERS_B_README

        table = super().read(file, format="cds", readme=readme, data_start=data_start)

        table.meta["data_path"] = file
        table.meta["readme_path"] = readme
        return table

    def ut1_utc_source(self, i):
        return np.ones_like(i) * FROM_IERS_B

    def dcip_source(self, i):
        return np.ones_like(i) * FROM_IERS_B

    def pm_source(self, i):
        return np.ones_like(i) * FROM_IERS_B


class IERS_Auto(IERS_A):

    iers_table = None

    @classmethod
    def open(cls):
        if not conf.auto_download:
            cls.iers_table = IERS_B.open()
            return cls.iers_table

        all_urls = (conf.iers_auto_url, conf.iers_auto_url_mirror)

        if cls.iers_table is not None:

            if cls.iers_table.meta.get("data_url") in all_urls:
                return cls.iers_table

        for url in all_urls:
            try:
                filename = download_file(url, cache=True)
            except Exception as err:
                warn(f"failed to download {url}: {err}", IERSWarning)
                continue

            try:
                cls.iers_table = cls.read(file=filename)
            except Exception as err:
                warn(f"malformed IERS table from {url}: {err}", IERSWarning)
                continue
            cls.iers_table.meta["data_url"] = url
            break

        else:
            warn("unable to download valid IERS file, using local IERS-B", IERSWarning)
            cls.iers_table = IERS_B.open()

        return cls.iers_table

    def _check_interpolate_indices(self, indices_orig, indices_clipped, max_input_mjd):
        predictive_mjd = self.meta["predictive_mjd"]

        auto_max_age = _none_to_float(conf.auto_max_age)
        if (
            max_input_mjd > predictive_mjd
            and self.time_now.mjd - predictive_mjd > auto_max_age
        ):
            raise ValueError(INTERPOLATE_ERROR.format(auto_max_age))

    def _refresh_table_as_needed(self, mjd):
        max_input_mjd = np.max(mjd)
        now_mjd = self.time_now.mjd

        fpi = self.meta["predictive_index"]
        predictive_mjd = self.meta["predictive_mjd"]

        auto_max_age = _none_to_float(conf.auto_max_age)

        if auto_max_age < 10:
            raise ValueError(
                "IERS auto_max_age configuration value must be larger than 10 days"
            )

        if max_input_mjd > predictive_mjd and (now_mjd - predictive_mjd) > auto_max_age:
            all_urls = (conf.iers_auto_url, conf.iers_auto_url_mirror)

            try:
                filename = download_file(all_urls[0], sources=all_urls, cache="update")
            except Exception as err:
                warn(
                    AstropyWarning(
                        f'failed to download {" and ".join(all_urls)}: {err}.\nA'
                        " coordinate or time-related calculation might be compromised"
                        " or fail because the dates are not covered by the available"
                        ' IERS file.  See the "IERS data access" section of the'
                        " astropy documentation for additional information on working"
                        " offline."
                    )
                )
                return

            new_table = self.__class__.read(file=filename)
            new_table.meta["data_url"] = str(all_urls[0])

            if new_table["MJD"][-1] > self["MJD"][-1]:
                new_fpi = np.searchsorted(
                    new_table["MJD"].value, predictive_mjd, side="right"
                )
                n_replace = len(self) - fpi
                self[fpi:] = new_table[new_fpi : new_fpi + n_replace]

                if new_table["MJD"][new_fpi + n_replace] - self["MJD"][-1] != 1.0 * u.d:
                    raise ValueError("unexpected gap in MJD when refreshing IERS table")

                for row in new_table[new_fpi + n_replace :]:
                    self.add_row(row)

                self.meta.update(new_table.meta)
            else:
                warn(
                    IERSStaleWarning(
                        "IERS_Auto predictive values are older than"
                        f" {conf.auto_max_age} days but downloading the latest table"
                        " did not find newer values"
                    )
                )

    @classmethod
    def _substitute_iers_b(cls, table):
        iers_b = IERS_B.open()
        mjd_b = table["MJD"][np.isfinite(table["UT1_UTC_B"])]
        i0 = np.searchsorted(iers_b["MJD"], mjd_b[0], side="left")
        i1 = np.searchsorted(iers_b["MJD"], mjd_b[-1], side="right")
        iers_b = iers_b[i0:i1]
        n_iers_b = len(iers_b)
        if n_iers_b > 0:
            if not u.allclose(table["MJD"][:n_iers_b], iers_b["MJD"]):
                raise ValueError(
                    "unexpected mismatch when copying IERS-B values into IERS-A table."
                )
            table["UT1_UTC_B"][:n_iers_b] = iers_b["UT1_UTC"]
            table["PM_X_B"][:n_iers_b] = iers_b["PM_x"]
            table["PM_Y_B"][:n_iers_b] = iers_b["PM_y"]
            table["dX_2000A_B"][:n_iers_b] = iers_b["dX_2000A"]
            table["dY_2000A_B"][:n_iers_b] = iers_b["dY_2000A"]

        return table


class earth_orientation_table(ScienceState):
    """Default IERS table for Earth rotation and reference systems service.

    These tables are used to calculate the offsets between ``UT1`` and ``UTC``
    and for conversion to Earth-based coordinate systems.

    The state itself is an IERS table, as an instance of one of the
    `~astropy.utils.iers.IERS` classes.  The default, the auto-updating
    `~astropy.utils.iers.IERS_Auto` class, should suffice for most
    purposes.

    Examples
    --------
    To temporarily use the IERS-B file packaged with astropy::

      >>> from astropy.utils import iers
      >>> from astropy.time import Time
      >>> iers_b = iers.IERS_B.open(iers.IERS_B_FILE)
      >>> with iers.earth_orientation_table.set(iers_b):
      ...     print(Time('2000-01-01').ut1.isot)
      2000-01-01T00:00:00.355

    To use the most recent IERS-A file for the whole session::

      >>> iers_a = iers.IERS_A.open(iers.IERS_A_URL)  # doctest: +SKIP
      >>> iers.earth_orientation_table.set(iers_a)  # doctest: +SKIP
      <ScienceState earth_orientation_table: <IERS_A length=17463>...>

    To go back to the default (of `~astropy.utils.iers.IERS_Auto`)::

      >>> iers.earth_orientation_table.set(None)  # doctest: +SKIP
      <ScienceState earth_orientation_table: <IERS_Auto length=17428>...>
    """

    _value = None

    @classmethod
    def validate(cls, value):
        if value is None:
            value = IERS_Auto.open()
        if not isinstance(value, IERS):
            raise ValueError("earth_orientation_table requires an IERS Table.")
        return value


class LeapSeconds(QTable):


    _re_expires = re.compile(r"^#.*File expires on[:\s]+(\d+\s\w+\s\d+)\s*$")
    _expires = None
    _auto_open_files = [
        "erfa",
        IERS_LEAP_SECOND_FILE,
        "system_leap_second_file",
        "iers_leap_second_auto_url",
        "ietf_leap_second_auto_url",
    ]
    """Files or conf attributes to try in auto_open."""

    @classmethod
    def open(cls, file=None, cache=False):
        if file is None:
            return cls.auto_open()

        if file.lower() == "erfa":
            return cls.from_erfa()

        if urlparse(file).netloc:
            file = download_file(file, cache=cache)

        try:
            return cls.from_iers_leap_seconds(file)
        except Exception:
            return cls.from_leap_seconds_list(file)

    @staticmethod
    def _today():
        s = "{0.year:04d}-{0.month:02d}-{0.day:02d}".format(datetime.utcnow())
        return Time(s, scale="tai", format="iso", out_subfmt="date")

    @classmethod
    def auto_open(cls, files=None):
        offset = 180 - (30 if conf.auto_max_age is None else conf.auto_max_age)
        good_enough = cls._today() + TimeDelta(offset, format="jd")

        if files is None:
            files = [getattr(conf, f, f) for f in cls._auto_open_files]

        files = [f for f in files if f]

        trials = [
            (f, True) for f in files if not urlparse(f).netloc or is_url_in_cache(f)
        ]
        if conf.auto_download:
            trials += [(f, False) for f in files if urlparse(f).netloc]

        self = None
        err_list = []
        for f, allow_cache in trials:
            if not allow_cache:
                clear_download_cache(f)

            try:
                trial = cls.open(f, cache=True)
            except Exception as exc:
                err_list.append(exc)
                continue

            if self is None or trial.expires > self.expires:
                self = trial
                self.meta["data_url"] = str(f)
                if self.expires > good_enough:
                    break

        if self is None:
            raise ValueError(
                "none of the files could be read. The "
                f"following errors were raised:\n {err_list}"
            )

        if self.expires < self._today() and conf.auto_max_age is not None:
            warn("leap-second file is expired.", IERSStaleWarning)

        return self

    @property
    def expires(self):
        return self._expires

    @classmethod
    def _read_leap_seconds(cls, file, **kwargs):
        expires = None
        with get_readable_fileobj(file) as fh:
            lines = fh.readlines()
            for line in lines:
                match = cls._re_expires.match(line)
                if match:
                    day, month, year = match.groups()[0].split()
                    month_nb = MONTH_ABBR.index(month[:3]) + 1
                    expires = Time(
                        f"{year}-{month_nb:02d}-{day}", scale="tai", out_subfmt="date"
                    )
                    break
            else:
                raise ValueError(f"did not find expiration date in {file}")

        self = cls.read(lines, format="ascii.no_header", **kwargs)
        self._expires = expires
        return self

    @classmethod
    def from_iers_leap_seconds(cls, file=IERS_LEAP_SECOND_FILE):
        return cls._read_leap_seconds(
            file, names=["mjd", "day", "month", "year", "tai_utc"]
        )

    @classmethod
    def from_leap_seconds_list(cls, file):
        from astropy.io.ascii import convert_numpy

        names = ["ntp_seconds", "tai_utc", "comment", "day", "month", "year"]
        self = cls._read_leap_seconds(
            file,
            names=names,
            include_names=names[:2],
            converters={"ntp_seconds": [convert_numpy(np.int64)]},
        )
        self["mjd"] = (self["ntp_seconds"] / 86400 + 15020).round()
        isot = Time(self["mjd"], format="mjd", scale="tai").isot
        ymd = np.array(
            [[int(part) for part in t.partition("T")[0].split("-")] for t in isot]
        )
        self["year"], self["month"], self["day"] = ymd.T
        return self

    @classmethod
    def from_erfa(cls, built_in=False):
        current = cls(erfa.leap_seconds.get())
        current._expires = Time(
            "{0.year:04d}-{0.month:02d}-{0.day:02d}".format(erfa.leap_seconds.expires),
            scale="tai",
        )
        if not built_in:
            return current

        try:
            erfa.leap_seconds.set(None)
            return cls.from_erfa(built_in=False)
        finally:
            erfa.leap_seconds.set(current)

    def update_erfa_leap_seconds(self, initialize_erfa=False):
        if initialize_erfa == "empty":
            erfa.leap_seconds.set(self)
            return len(self)

        if initialize_erfa:
            erfa.leap_seconds.set()
            if initialize_erfa == "only":
                return 0

        return erfa.leap_seconds.update(self)
