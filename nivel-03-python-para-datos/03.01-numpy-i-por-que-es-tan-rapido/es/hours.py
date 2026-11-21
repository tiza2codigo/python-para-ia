import numpy as np

# Duración en minutos de seis películas
durations = np.array([136, 105, 116, 194, 81, 125])
hours = np.round(durations / 60, 2)

print(hours)
print("Media:", np.round(hours.mean(), 2))
print("Máxima:", hours.max())
print(durations.dtype, hours.dtype, hours.shape)
