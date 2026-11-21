"""CineBot's website: a chat and recommendations, talking to the API."""
import os

import httpx
import streamlit as st

API = os.environ.get("CINEBOT_API", "http://localhost:8000")

st.title("CineBot")
chat, recs = st.tabs(["Chat", "Recommendations"])
if "messages" not in st.session_state:
    st.session_state.messages = []

with chat:
    box = st.container(height=380)
    for message in st.session_state.messages:
        box.chat_message(message["role"]).write(message["content"])
    question = st.chat_input("Ask CineBot")
    if question:
        box.chat_message("user").write(question)
        data = {"question": question, "history": st.session_state.messages}
        reply = httpx.post(f"{API}/ask", json=data, timeout=120).json()
        box.chat_message("assistant").write(reply["answer"])
        st.session_state.messages += [{"role": "user", "content": question},
                                      {"role": "assistant", "content": reply["answer"]}]


@st.cache_data
def titles() -> list[str]:
    return httpx.get(f"{API}/titles").json()


with recs:
    title = st.selectbox("A movie you like", titles())
    min_rating = st.slider("Minimum rating", 0.0, 10.0, 7.0, step=0.5)
    if st.button("Recommend"):
        data = {"title": title, "min_rating": min_rating}
        movies = httpx.post(f"{API}/recommend", json=data).json()
        st.dataframe(movies)
