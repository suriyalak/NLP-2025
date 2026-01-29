import streamlit as st
from agent import ask_pizza_bot


def call_agent(question):
   response = question # ต้องส่ง query ไปให้กับ llm ที่ผ่าน RAG มา แล้วตอบกลับ
   return response


# Streamlit app
st.title("Professor Pizza🍕")

# with st.sidebar:
#     st.header("Chat")


if query := st.chat_input("Ask your question"):
    st.chat_message("User").write(query)

    response = call_agent(query)
    st.chat_message("Professor Pizza").write(response)




