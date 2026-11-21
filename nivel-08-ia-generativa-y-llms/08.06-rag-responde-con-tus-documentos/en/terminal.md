# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `demo_indexar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python cards.py
Drama movie: The Signal of the Shadow (1996), rated 7.4. A retired detective in the
mountains reunites with the brother they haven't seen in twenty years. What starts
as a game gets complicated. Reviews: The pacing is brilliant. The pacing grabs you
from the start. I'd watch it again tomorrow. The ending is brilliant. I loved the
direction. The pacing has its ups and downs. I'd watch it again tomorrow.
1354 cards in 13 seconds
```

**terminal** · `demo_respuesta`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "What sci-fi movie
with good reviews would you recommend?"
[3599] The Mask of the Summer · Sci-Fi · 5.3
[4207] The Island of the Planet · Sci-Fi · 9.4
[2404] The Echo of the Signal · Sci-Fi · 7.2
[1615] The Night in Venice · Sci-Fi · 7.1
[2010] The Garden of the Key · Sci-Fi · 6.5

Based on the reviews, "The Island of the Planet" [4207] is highly recommended with a
9.4 rating, praised for its editing, soundtrack, and visual design. "The Echo of the
Signal" [2404] also receives a 7.2 rating and is noted for its cinematography and
pacing. "The Night in Venice" [1615] has a 7.1 rating and is described as
entertaining with a strong ending. All these movies are considered sci-fi with good
reviews.
```

**terminal** · `error_sin_rag`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python ask.py "Name three sci-fi
movies from the CineBot catalog rated above 8."
Here are three sci-fi movies from the CineBot catalog rated above 8:
1. **"Arrival" (2016)**
   - Directed by Denis Villeneuve
   - A gripping exploration of communication and time, featuring a linguist…
2. **"Ex Machina" (2014)**
   - Directed by Alex Garland
   - …
3. **"The Matrix" (1999)**
   - Directed by Andy Wolk
   - …
```

**terminal** · `error_comprobar`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python check.py "Arrival" "Ex
Machina" "The Matrix"
Arrival: not in the catalog
Ex Machina: not in the catalog
The Matrix: not in the catalog
```

**terminal** · `error_con_rag`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "Name three sci-fi
movies from the CineBot catalog rated above 8."
[3599] The Mask of the Summer · Sci-Fi · 5.3
[477] Hugo's Mirror · Sci-Fi · 7.5
[2286] The Garden in Kyoto · Sci-Fi · 6.4
[1242] Martín and the Lighthouse · Sci-Fi · 7.5
[2000] The Memory and the Inheritance · Sci-Fi · 7.2

Three sci-fi movies from the CineBot catalog rated above 8 are: [2000] The Memory
and the Inheritance (2014), [477] Hugo's Mirror (2009), and [2286] The Garden in
Kyoto (1981).
```

**terminal** · `error_con_rag`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python check.py "The Memory and the
Inheritance" "Hugo's Mirror" "The Garden in Kyoto"
The Memory and the Inheritance: [2000] Sci-Fi · 7.2
Hugo's Mirror: [477] Sci-Fi · 7.5
The Garden in Kyoto: [2286] Sci-Fi · 6.4
```

**terminal** · `error_no_lo_sabe`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "What's the rating of
Arrival on CineBot?"
[4686] The Flight and the Signal · Sci-Fi · 7.1
[1446] Hugo's Flight · Thriller · 7.8
[3293] The Flight in Lisbon · Sci-Fi · 6.3
[4218] Marco and the Journey · Sci-Fi · 8.0
[2887] The Signal and the Echo · Sci-Fi · 6.9

The context does not mention the rating of the movie "Arrival" by CineBot.
```

**terminal** · `error_filtros`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python rag.py "Name three sci-fi
movies from the CineBot catalog rated above 8."
[3599] The Mask of the Summer · Sci-Fi · 5.3
[477] Hugo's Mirror · Sci-Fi · 7.5
[2286] The Garden in Kyoto · Sci-Fi · 6.4
[1242] Martín and the Lighthouse · Sci-Fi · 7.5
[2000] The Memory and the Inheritance · Sci-Fi · 7.2

Three sci-fi movies from the CineBot catalog rated above 8 are: [3599] The Mask of
the Summer (1994), [477] Hugo's Mirror (2009), and [2000] The Memory and the
Inheritance (2014).
```

**terminal** · `ejercicio_resultado`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python chunks.py
361 words → 12 chunks
1: The acting is the worst part of the movie. The soundtrack does the job. Fine for
a lazy afternoon. I loved the acting. The visual design works so well. The script is
fine, if unsurprising. Highly recommended. The cast really
2: script is fine, if unsurprising. Highly recommended. The cast really moved me.
Highly recommended. The acting is fine, if unsurprising. The editing is top-notch.
Meh. The script works so well. The cinematography is the best I've seen this year.
I'd
k=2: The reviews praise the ending as brilliant and highlight its impact, but also
mention that it is the worst part of the movie. Some reviewers find it strong, while
others find it weak.
k=8: The reviews generally praise the ending as brilliant and moving, with some
noting it as the worst part of the movie. Others find it decent and watchable, while
a few criticize it as weak and unremarkable.
```
