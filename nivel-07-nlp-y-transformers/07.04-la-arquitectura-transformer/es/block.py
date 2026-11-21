import torch
from torch import nn

torch.manual_seed(42)


class Block(nn.Module):
    def __init__(self, d_model=64, n_heads=4, d_ff=256):
        super().__init__()
        self.attn = nn.MultiheadAttention(d_model, n_heads, batch_first=True)
        self.norm1 = nn.LayerNorm(d_model)
        self.ff = nn.Sequential(nn.Linear(d_model, d_ff), nn.ReLU(),
                                nn.Linear(d_ff, d_model))
        self.norm2 = nn.LayerNorm(d_model)

    def forward(self, x, mask=None):
        a, w = self.attn(x, x, x, attn_mask=mask)
        x = self.norm1(x + a)
        x = self.norm2(x + self.ff(x))
        return x, w


# vocabulario de 1000 tokens y hasta 100 posiciones
tok_emb = nn.Embedding(1000, 64)
pos_emb = nn.Embedding(100, 64)
# una frase de 5 tokens (ids inventados)
ids = torch.tensor([[12, 7, 431, 88, 5]])
x = tok_emb(ids) + pos_emb(torch.arange(5))
print("ids:", ids.shape)
print("x:  ", x.shape)

block = Block()
y, w = block(x)
print("y:  ", y.shape)
print("w:  ", w.shape)

print("parámetros:", sum(p.numel() for p in block.parameters()))
for name, part in block.named_children():
    print("  ", name, sum(p.numel() for p in part.parameters()))

layer = nn.TransformerEncoderLayer(64, 4, dim_feedforward=256, batch_first=True)
print("TransformerEncoderLayer:", sum(p.numel() for p in layer.parameters()))

print(w[0].detach().numpy().round(2))
mask = torch.triu(torch.ones(5, 5, dtype=torch.bool), diagonal=1)
y, w = block(x, mask)
print(w[0].detach().numpy().round(2))
