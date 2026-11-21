import torch
from torch import nn

torch.manual_seed(42)
# La capa del 7.4: d_model 64, 4 cabezas y red de avance de 256
layer = nn.TransformerEncoderLayer(64, 4, dim_feedforward=256, batch_first=True)
encoder = nn.TransformerEncoder(layer, num_layers=2)

# Una frase de 6 tokens, cada uno con su vector de 64 números
x = torch.randn(1, 6, 64)
y = encoder(x)
print("entrada:", x.shape)
print("salida: ", y.shape)
