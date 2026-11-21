# En la terminal

Las órdenes y las salidas reales que se ven en el vídeo, en orden.

**terminal** · `demo_formas`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python block.py
ids: torch.Size([1, 5])
x:   torch.Size([1, 5, 64])
y:   torch.Size([1, 5, 64])
w:   torch.Size([1, 5, 5])
```

**terminal** · `demo_params`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python block.py
ids: torch.Size([1, 5])
x:   torch.Size([1, 5, 64])
y:   torch.Size([1, 5, 64])
w:   torch.Size([1, 5, 5])
parámetros: 49984
   attn 16640
   norm1 128
   ff 33088
   norm2 128
TransformerEncoderLayer: 49984
```

**terminal** · `demo_mascara`

```text
TransformerEncoderLayer: 49984
[[0.24 0.18 0.28 0.14 0.17]
 [0.19 0.08 0.44 0.2  0.1 ]
 [0.14 0.3  0.09 0.3  0.18]
 [0.31 0.14 0.2  0.21 0.15]
 [0.21 0.22 0.15 0.23 0.19]]
[[1.   0.   0.   0.   0.  ]
 [0.71 0.29 0.   0.   0.  ]
 [0.28 0.53 0.19 0.   0.  ]
 [0.34 0.16 0.24 0.26 0.  ]
 [0.21 0.22 0.15 0.23 0.19]]
```

**terminal** · `ejercicio_tabla`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python params.py
d_model  cabezas  parámetros
     64        1      49,984
     64        4      49,984
     64        8      49,984
    128        1     198,272
    128        4     198,272
    128        8     198,272
    256        1     789,760
    256        4     789,760
    256        8     789,760
    768       12   7,087,872
```
