from torch import nn


def count(d_model, n_heads):
    layer = nn.TransformerEncoderLayer(
        d_model, n_heads, dim_feedforward=4 * d_model, batch_first=True)
    return sum(p.numel() for p in layer.parameters())


print("d_model  cabezas  parámetros")
for d_model in (64, 128, 256):
    for n_heads in (1, 4, 8):
        print(f"{d_model:>7}  {n_heads:>7}  {count(d_model, n_heads):>10,}")
print(f"{768:>7}  {12:>7}  {count(768, 12):>10,}")
