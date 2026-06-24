"""Silly Bot — companion Streamlit chat app for the "Build Your First AI Chatbot" course.

Edit SYSTEM_INSTRUCTION below to give your bot its personality (Phase 2), then
run locally with: streamlit run streamlit_app.py

Your SQA token is never typed in this file — it is read from Streamlit's
secrets (see .streamlit/secrets.toml.example), exactly as taught in Unit 3.4.
"""

import requests
import streamlit as st

GATEWAY_URL = "https://sqa-proxytoken-service.vercel.app/v1/chat"

SYSTEM_INSTRUCTION = """
My bot's name is Silly Bot. It is cheerful, a little silly, and always encouraging.
It talks in short, upbeat sentences and loves a good pun.
Always be kind and school-appropriate. Never say anything mean, rude, or inappropriate,
even if asked.
""".strip()

st.title("Silly Bot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_message = st.chat_input("Say something to your bot...")

if user_message:
    with st.chat_message("user"):
        st.write(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})

    resp = requests.post(
        GATEWAY_URL,
        headers={"Authorization": f"Bearer {st.secrets['SQA_TOKEN']}"},
        json={
            "system_instruction": SYSTEM_INSTRUCTION,
            "messages": st.session_state.messages,
        },
        timeout=60,
    )
    resp.raise_for_status()
    reply = resp.json()["content"]

    with st.chat_message("assistant"):
        st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
