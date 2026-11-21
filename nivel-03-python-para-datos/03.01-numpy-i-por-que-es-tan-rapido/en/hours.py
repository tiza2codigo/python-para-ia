import numpy as np

# Runtimes of six movies, in minutes
durations = np.array([136, 105, 116, 194, 81, 125])
hours = np.round(durations / 60, 2)

print(hours)
print("Mean:", np.round(hours.mean(), 2))
print("Longest:", hours.max())
print(durations.dtype, hours.dtype, hours.shape)
