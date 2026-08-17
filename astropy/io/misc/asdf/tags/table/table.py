import numpy as np
from asdf.tags.core.ndarray import NDArrayType

from astropy import table
from astropy.io.misc.asdf.types import AstropyAsdfType, AstropyType


class TableType:

    _compat = False

    @classmethod
    def from_tree(cls, node, ctx):
        meta = node.get("meta", {})

        if cls._compat:
            return table.Table(node["columns"], meta=meta)

        if node.get("qtable", False):
            t = table.QTable(meta=node.get("meta", {}))
        else:
            t = table.Table(meta=node.get("meta", {}))

        for name, col in zip(node["colnames"], node["columns"]):
            t[name] = col

        return t

    @classmethod
    def to_tree(cls, data, ctx):
        columns = [data[name] for name in data.colnames]

        node = dict(columns=columns)
        if not cls._compat:
            node["colnames"] = data.colnames
            node["qtable"] = isinstance(data, table.QTable)
        if data.meta:
            node["meta"] = data.meta

        return node

    @classmethod
    def assert_equal(cls, old, new):
        assert old.meta == new.meta
        try:
            NDArrayType.assert_equal(np.array(old), np.array(new))
        except (AttributeError, TypeError, ValueError):
            for col0, col1 in zip(old, new):
                try:
                    NDArrayType.assert_equal(np.array(col0), np.array(col1))
                except (AttributeError, TypeError, ValueError):
                    assert col0 == col1


class AstropyTableType(TableType, AstropyType):

    name = "table/table"
    types = ["astropy.table.Table"]
    requires = ["astropy"]


class AsdfTableType(TableType, AstropyAsdfType):

    name = "core/table"
    types = ["astropy.table.Table"]
    requires = ["astropy"]
    _compat = True


class ColumnType(AstropyAsdfType):
    name = "core/column"
    types = ["astropy.table.Column", "astropy.table.MaskedColumn"]
    requires = ["astropy"]
    handle_dynamic_subclasses = True

    @classmethod
    def from_tree(cls, node, ctx):
        data = node["data"]
        name = node["name"]
        description = node.get("description")
        unit = node.get("unit")
        meta = node.get("meta", None)

        return table.Column(
            data=data._make_array(),
            name=name,
            description=description,
            unit=unit,
            meta=meta,
        )

    @classmethod
    def to_tree(cls, data, ctx):
        node = {
            "data": data.data,
            "name": data.name,
        }
        if data.description:
            node["description"] = data.description
        if data.unit:
            node["unit"] = data.unit
        if data.meta:
            node["meta"] = data.meta

        return node

    @classmethod
    def assert_equal(cls, old, new):
        assert old.meta == new.meta
        assert old.description == new.description
        assert old.unit == new.unit

        NDArrayType.assert_equal(np.array(old), np.array(new))
