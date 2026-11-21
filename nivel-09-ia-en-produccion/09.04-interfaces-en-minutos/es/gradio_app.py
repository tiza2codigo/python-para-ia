import gradio as gr

from cinebot.ml import recommend


def recommend_movies(title: str):
    return recommend(title)[["title", "year", "genre", "rating"]]


demo = gr.Interface(recommend_movies,
                    gr.Textbox(label="Una película que te guste"),
                    gr.Dataframe(label="Te van a gustar"))
demo.launch()
