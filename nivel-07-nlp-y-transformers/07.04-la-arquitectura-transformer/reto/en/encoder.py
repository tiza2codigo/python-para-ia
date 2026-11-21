import torch
from torch import nn

torch.manual_seed(42)
# The layer from 7.4: d_model 64, 4 heads, feed-forward of 256
layer = nn.TransformerEncoderLayer(64, 4, dim_feedforward=256, batch_first=True)
encoder = nn.TransformerEncoder(layer, num_layers=2)

# One sentence of 6 tokens, each one a vector of 64 numbers
x = torch.randn(1, 6, 64)
y = encoder(x)
print("input: ", x.shape)
print("output:", y.shape)
