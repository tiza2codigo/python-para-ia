import numpy as np

# 1. Natural frequencies: 1,000 reviews
reviews = 1000
fake = 20
caught = fake * 0.9  # the detector catches 18
false_alarms = (reviews - fake) * 0.05  # and flags 49 by mistake
print("flagged:", caught + false_alarms)
print("P(fake | flagged):", round(caught / (caught + false_alarms), 3))

# 2. Simulation: 100,000 reviews
rng = np.random.default_rng(42)
n = 100_000
is_fake = rng.random(n) < 0.02
flagged = np.where(is_fake, rng.random(n) < 0.9, rng.random(n) < 0.05)
print("fake:", is_fake.sum(), "flagged:", flagged.sum())
print("P(fake | flagged):", is_fake[flagged].mean().round(3))
