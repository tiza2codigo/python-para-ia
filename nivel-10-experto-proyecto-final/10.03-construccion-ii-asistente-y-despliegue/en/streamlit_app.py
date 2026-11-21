"""CineBot's website: with the API, the full assistant; without it, light mode."""
import logging
import os
import time
from importlib.metadata import version

import httpx
import streamlit as st

from cinebot.card import movie_card
from cinebot.config import settings
from cinebot.light import CATALOG, answer
from cinebot.ml import recommend

logging.basicConfig(level=settings.log_level,
                    format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("cinebot")
COLUMNS = ["title", "year", "genre", "rating"]
API = os.environ.get("CINEBOT_API")  # no API in the cloud: light mode


@st.cache_resource
def started() -> float:
    log.info("CineBot %s started", version("cinebot"))
    return time.time()


def reply_to(question: str) -> str:
    if not API:
        return answer(question)
    data = {"question": question, "history": st.session_state.messages}
    return httpx.post(f"{API}/ask", json=data, timeout=120).json()["answer"]


st.title("CineBot")
chat, sheet, recs = st.tabs(["Chat", "Movie card", "Recommendations"])
if "messages" not in st.session_state:
    st.session_state.messages = []

with chat:
    box = st.container(height=380)
    for message in st.session_state.messages:
        box.chat_message(message["role"]).write(message["content"])
    question = st.chat_input("Ask CineBot")
    if question:
        start = time.perf_counter()
        reply = reply_to(question)
        log.info("chat: %.0f ms", (time.perf_counter() - start) * 1000)
        box.chat_message("user").write(question)
        box.chat_message("assistant").write(reply)
        st.session_state.messages += [{"role": "user", "content": question},
                                      {"role": "assistant", "content": reply}]

with sheet:
    title = st.selectbox("Movie", sorted(CATALOG["title"]), index=None)
    if title:
        movie_id = CATALOG.loc[CATALOG["title"] == title, "movie_id"].iloc[0]
        card = movie_card(int(movie_id))
        rating, predicted, leo = st.columns(3)
        rating.metric("Rating", card["rating"])
        predicted.metric("Predicted rating", card["predicted_rating"])
        leo.metric("Leo will like it", f"{card['leo_likes']:.0%}")
        reviews = card["reviews"]
        if reviews['count']:
            st.write(f"What people think: {reviews['count']} reviews, "
                     f"{reviews['positive']:.0%} positive")
        st.write(f"Poster genre: {card['poster_genre'] or 'local only'}")
        st.dataframe(card["similar"], hide_index=True)
        st.caption(card["explanation"])

with recs:
    title = st.selectbox("A movie you like", sorted(CATALOG["title"]))
    min_rating = st.slider("Minimum rating", 0.0, 10.0, 7.0, step=0.5)
    if st.button("Recommend"):
        found = recommend(title, k=20)
        found = found[found["rating"] >= min_rating].head(5)
        log.info("recommend: %s -> %d movies", title, len(found))
        st.dataframe(found[COLUMNS], hide_index=True)

minutes = round((time.time() - started()) / 60)
st.caption(f"CineBot v{version('cinebot')} · up {minutes} min")
