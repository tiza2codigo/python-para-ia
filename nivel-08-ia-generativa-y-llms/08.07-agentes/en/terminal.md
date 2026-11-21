# In the terminal

The commands and real outputs shown in the video, in order.

**terminal** · `demo_marcha`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python agent.py
Step 1: search_catalog({'genre': 'Sci-Fi', 'min_rating': 9})
   → [{"movie_id":913,"title":"Teo's Dream"},{"movie_id":4207,"title":"The Island o…
Step 2: get_reviews_summary({'movie_id': 913})
   → {"movie_id": 913, "reviews": 3, "positive_pct": 100}
Step 3: get_reviews_summary({'movie_id': 4207})
   → {"movie_id": 4207, "reviews": 6, "positive_pct": 67}
Step 4: compare_movies({'ids': [913, 4207]})
   → [{"title":"Teo's Dream","year":1960,"rating":9.5,"votes":10596},{"title":"The …
CineBot: Teo's Dream is a 1960 Sci-Fi film rated 9.5 with 10,596 votes, and it has
100% positive reviews. The Island of the Planet is a 1975 Sci-Fi film rated 9.4 with
15,321 votes, and it has 67% positive reviews.

I recommend Teo's Dream for its high rating and positive reviews.
10 messages in memory
```

**terminal** · `ejercicio_si`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python booking.py
Step 1: book_ticket({'title': "Teo's Dream", 'time': '10:00 PM'})
Book "Teo's Dream" at 10:00 PM? (y/n) y
(simulation) Ticket booked: Teo's Dream, 10:00 PM
   → Ticket booked.
CineBot: Ticket booked. Enjoy watching Teo's Dream at 10:00 PM!
```

**terminal** · `ejercicio_no`

```text
PS C:\Users\leo\curso-python-ia\cinebot> uv run python booking.py
Step 1: book_ticket({'title': "Teo's Dream", 'time': '10:00 PM'})
Book "Teo's Dream" at 10:00 PM? (y/n) n
   → The user said no. Nothing was booked.
CineBot: The user declined to book a ticket. There is no available slot for "Teo's
Dream" at 10:00 PM.
```
