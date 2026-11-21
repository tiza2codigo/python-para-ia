# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
1. **Teo's Dream** (1960) – A classic sci-fi film…
2. **The Island of the Planet** (1975) – A thought…
…
```

**schema (trimmed)** · `esquema`

```text
{"type": "object",
 "properties": {
   "sentiment": {"type": "string",
                 "enum": ["positive", "negative", "neutral"]},
   "keywords": {"type": "array",
                "items": {"type": "string"}}},
 "required": ["sentiment", "keywords"]}
```

**terminal** · `demo1_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python structured.py
positive ['soundtrack', 'moved me', 'must-see']
neutral ['acting', 'editing', 'meh', 'best', 'not bad', 'negative', 'neutral']
positive ['soundtrack', 'editing', 'moved me', 'lazy afternoon', 'does the job']
```

**terminal** · `demo1_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python structured.py
positive ['soundtrack', 'moved me', 'must-see']
neutral ['acting', 'editing', 'meh']
positive ['soundtrack', 'editing', 'moved me], ']
```

**terminal** · `demo2_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python tools.py
Asks for: search_catalog {'genre': 'Sci-Fi', 'min_rating': 8}
Result: [{"title":"Teo's Dream","year":1960,"rating":9.5},{"title":"The Island…
Here are some sci-fi movies rated **8 or higher** (with ratings from 8.8 or higher):

1. **Teo's Dream** (1960) – A classic sci-fi film with a unique blend of…
2. **The Island of the Planet** (1975) – A thought-provoking and visually…
3. **Greta's Ice** (2015) – A gripping and emotionally powerful sci-fi film…
…
```

**terminal** · `ejercicio_salida`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python cinebot_tools.py
Asks for: get_movie {'title': "Teo's Dream"}
Asks for: search_catalog {'genre': 'Animation', 'min_rating': 9}
### Answers to Your Questions:
1. **Who directed *Teo's Dream*?**
   The film *Teo's Dream* was directed by **Maya Vidal**.
2. **How long is *Teo's Dream*?**
   *Teo's Dream* is approximately **126 minutes** long.
3. **Which animated movies are rated 9 or higher?**
   Here are some animated movies rated 9 or higher:
   - **The Bridge of the Coast** (2014) – Rating: 9.6
   - **The Forbidden City** (1960) – Rating: 9.1
   - **The Codex in the Fog** (2003) – Rating: 9.1
…
```
