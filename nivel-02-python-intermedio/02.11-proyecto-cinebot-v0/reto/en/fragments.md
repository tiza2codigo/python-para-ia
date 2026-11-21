# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `reto`

```python
import numpy as np

rng = np.random.default_rng(42)
d = rng.integers(80, 181, 1_000_000)
print((d / 60).mean())
print(d.sum() / 60)
```
