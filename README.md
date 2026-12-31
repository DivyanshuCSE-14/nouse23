# pykit

A clean, zero-dependency Python toolkit featuring classic data structures, algorithms, math and string utilities, collection helpers, functional decorators, validators, and formatters.

## Quick Start

```python
from pykit.algorithms.sorting import merge_sort
from pykit.data_structures import LRUCache
from pykit.strings import slugify

cache = LRUCache(capacity=128)
cache.put("title", slugify("Hello World from pykit!"))
print(cache.get("title"))          # hello-world-from-pykit
print(merge_sort([5, 2, 9, 1, 3])) # [1, 2, 3, 5, 9]
```

## Module Map

- `pykit.data_structures` — Linear, heap, hash, tree, DSU, cache, and graph structures
- `pykit.algorithms` — Sorting, searching, graph, and DP algorithms
- `pykit.math` — Number theory, statistics, vectors, matrices, and base conversion
- `pykit.strings` — Case conversion, slugify, distance, KMP, RLE, templates, masking
- `pykit.collections` — Chunk, flatten, unique, group_by, partition, window, deep mapping
- `pykit.functional` — `compose`, `pipe`, `memoize`, `retry`
- `pykit.validation` — Email, URL, IPv4, and numeric range validators
- `pykit.formatting` — Bytes, durations, ordinals, compact numbers, Markdown tables

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## Documentation

- [Data Structures](docs/data_structures.md)
- [Algorithms](docs/algorithms.md)
- [Utilities](docs/utilities.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## License

MIT — see [LICENSE](LICENSE).
