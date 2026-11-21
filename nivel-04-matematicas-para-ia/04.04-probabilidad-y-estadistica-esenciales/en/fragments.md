# Fragments

Code shown in the video that is not a complete program: parts of a file seen from a given line, intermediate versions and deliberate mistakes. The complete programs are the files in this folder.

## `dice.py` · `demo_codigo`

```python
import numpy as np

rng = np.random.default_rng(42)
n_dice = 1
rolls = rng.integers(1, 7, size=(10_000, n_dice)).sum(axis=1)

values, counts = np.unique(rolls, return_counts=True)
for value, count in zip(values, counts):
    if count >= 50:
        print(f"{value:3} {'#' * (count // 50)}")

print("mean:", rolls.mean().round(2), "std dev:", rolls.std().round(2))
```
