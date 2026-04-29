import requests
import streamlit as st


def get_essay_response(topic):
    response = requests.post(
        "http://127.0.0.1:8001/essay/invoke",
        json={"input": {"topic": topic}}
    )

    return response.json()["output"]


def get_poem_response(topic):
    response = requests.post(
        "http://127.0.0.1:8001/poem/invoke",
        json={"input": {"topic": topic}}
    )

    return response.json()["output"]


st.title("LangChain Demo With LLAMA2")

essay_topic = st.text_input("Write an essay on")
poem_topic = st.text_input("Write a poem on")

if essay_topic:
    st.write(get_essay_response(essay_topic))

if poem_topic:
    st.write(get_poem_response(poem_topic))