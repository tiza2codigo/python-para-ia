# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `gancho`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
CineBot: Hi! What do you feel like watching? (quit to finish)
You: Hi, I'm Leo. What do people think of The Codex in the Fog?
  [reviews_summary({'title': 'The Codex in the Fog'})]
CineBot: People think that "The Codex in the Fog" has great pacing, with many reviewers prai
sing its ability to grab the viewer from the start. The cinematography is also widely praise
d, with some reviewers noting that it has its ups and downs. The script is also highly prais
ed, with many reviewers noting that it is top-notch. Overall, it seems that "The Codex in th
e Fog" is a well-regarded film with many positive aspects.
  sources: The Codex in the Fog · The Codex and the Moon · The Signal of the Codex · The Cod
ex and the Fire
```

**terminal** · `preparar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv add ollama chromadb sentence-transformers
Resolved 131 packages in 195ms
Installed 56 packages in 7.04s
 + chromadb==1.5.9
 + ollama==0.6.3
 + sentence-transformers==6.3.0
```

**terminal** · `prueba_memoria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
You: Hi, I'm Leo. I love sci-fi.
CineBot: I love sci-fi too! What movie would you like to discuss?
You: What's my name and what do I like?
CineBot: Your name is Leo, and you like sci-fi. What movie would you like to discuss?
```

**terminal** · `prueba_memoria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
You: Hi, I'm Leo. I love sci-fi.
CineBot: "Blade Runner" is a classic sci-fi movie. It's about a special police officer who's
 tasked with tracking down advanced androids.
You: What's my name and what do I like?
CineBot: Your name is Leo, and you like "sci-fi".
```

**terminal** · `indice`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python index.py
5000 cards in 215 s
Iris's Codex (2016) · Sci-Fi · rating 8.3
The Fog of the River (2012) · Sci-Fi · rating 6.2
The Tide in Iceland (2013) · Sci-Fi · rating 6.2
The Wild Ocean (2017) · Action · rating 5.7
```

**terminal** · `rag_ask`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
Based on the cards, I can recommend "The Island of the Planet" (1975) and "The Key of the Jo
urney" (1984) as highly rated sci-fi movies with a rating of 9.4 and 8.7 respectively.
Sources: ['The Garden in Kyoto', 'The Island of the Planet', 'The Key of the Journey', 'The 
Mask of the Summer']
```

**terminal** · `prueba_tools`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
Tools: ["search_catalog({'genre': 'Sci-Fi', 'min_rating': 6.4})"]
CineBot: I don't know.
Tools: ["reviews_summary({'title': 'The Codex in the Fog'})"]
CineBot: People generally think highly of "The Codex in the Fog", praising its engaging paci
ng, effective cinematography, and strong script.
```

**terminal** · `memoria`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python try_bot.py
2 messages: ["Hi, I'm Leo."]
4 messages: ["Hi, I'm Leo.", 'Could you recommend a comedy?']
4 messages: ['Could you recommend a comedy?', 'And a horror one?']
```

**terminal** · `sesion_1`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run cinebot chat
CineBot: Hi! What do you feel like watching? (quit to finish)
You: Hi, I'm Leo. What do people think of The Codex in the Fog?
  [reviews_summary({'title': 'The Codex in the Fog'})]
CineBot: People think that "The Codex in the Fog" has great pacing, with many reviewers prai
sing its ability to grab the viewer from the start. The cinematography is also widely praise
d, with some reviewers noting that it has its ups and downs. The script is also highly prais
ed, with many reviewers noting that it is top-notch. Overall, it seems that "The Codex in th
e Fog" is a well-regarded film with many positive aspects.
  sources: The Codex in the Fog · The Codex and the Moon · The Signal of the Codex · The Cod
ex and the Fire
You: And what is it about?
  [get_movie({'title': 'The Codex in the Fog'})]
CineBot: I don't know.
  sources: The Forbidden Garden · Greta's Ice · Teo's Mask · Operation Letter
```

**terminal** · `sesion_2`

```text
You: Recommend me something similar to The Codex in the Fog.
  [similar_to({'title': 'The Codex in the Fog'})]
CineBot: If you liked "The Codex in the Fog", you might also enjoy "The Secret of the Trace"
, "The Song and the Bridge", or "The Key and the Mirror".
  sources: The Codex in the Fog · The Fog of the Codex · The Ice and the Fog · The Codex and
 the Fire
You: quit
```

**terminal** · `bateria_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run pytest
collected 33 items

tests\test_assistant.py FF.FF.......F.                   [ 42%]
tests\test_collection.py .....                           [ 57%]
tests\test_ml.py ....                                    [ 69%]
tests\test_movie.py ....                                 [ 81%]
tests\test_nlp.py ..                                     [ 87%]
tests\test_storage.py ...                                [ 96%]
tests\test_vision.py .                                   [100%]

FAILED tests/test_assistant.py::test_cinebot[scifi] - Asserti...
FAILED tests/test_assistant.py::test_cinebot[kids] - Assertio...
FAILED tests/test_assistant.py::test_cinebot[rating] - Assert...
FAILED tests/test_assistant.py::test_cinebot[genre] - Asserti...
FAILED tests/test_assistant.py::test_memory - assert 'Marta' ...
================ 5 failed, 28 passed in 15.13s ================
```
