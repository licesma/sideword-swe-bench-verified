

def realign_dtype(dtype, offsets):


    cls, args, state = dtype.__reduce__()

    names, fields = state[3:5]
    fields = fields.copy()

    itemsize = 0

    if fields is None or len(offsets) != len(names):
        raise ValueError(
            "Dtype must be a structured dtype, and length of offsets list "
            "must be the same as the number of fields.")

    for name, offset in zip(names, offsets):
        field = fields[name]
        itemsize = max(itemsize, offset + field[0].itemsize)

        if offset != field[1]:
            fields[name] = (field[0], offset)

    new_typespec = '|V{0}'.format(itemsize)

    new_state = state[:4] + (fields, itemsize) + state[6:]

    new_dtype = cls(new_typespec, *args[1:])
    new_dtype.__setstate__(new_state)

    return new_dtype
