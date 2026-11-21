def model_memory_gb(params_billions, bits):
    weights = params_billions * bits / 8  # miles de millones × bytes = GB
    return weights * 1.2  # un 20 % más para el contexto

BITS = [16, 8, 4]
print("     " + "".join(f"{bits:>6} bits" for bits in BITS))
for size in [1, 3, 8, 14, 70]:
    row = [f"{model_memory_gb(size, bits):8.1f} GB" for bits in BITS]
    print(f"{size:>4}B" + "".join(row))
