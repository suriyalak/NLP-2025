"""
Original
Author : Suriaylak
"""

import streamlit as st

def call_agent(question):
    response = retriever.invoke(question) # ต้องส่ง query ไปให้กับ llm ที่ผ่าน RAG มา แล้วตอบกลับ
    
    return response


st.title("JIxSAW Health Agent")

with st.sidebar:
    st.header('Setting')

if query := st.chat_input("Ask about your MRI"):
    st.chat_message("User").write(query)
    # st.chat_message("JIxSAW").write("ไม่ทราบ")

    response = call_agent(query)
    st.chat_message("JIxSAW").write(response)