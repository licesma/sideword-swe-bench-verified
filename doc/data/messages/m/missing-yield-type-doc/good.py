from typing import Iterator


def even_number_under(n: int) -> Iterator[int]:
    for i in range(n):
        if i % 2 == 1:
            continue
        yield i
