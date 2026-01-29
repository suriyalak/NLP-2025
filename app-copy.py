import streamlit as st

from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

def call_agent(question):
    model = OllamaLLM(model="llama3.2")

    template = """
    You are an exeprt in answering questions about a pizza restaurant

    Here are some relevant reviews: {response}

    Here is the question to answer: {question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model

    response = retriever.invoke(question) # ต้องส่ง query ไปให้กับ llm ที่ผ่าน RAG มา แล้วตอบกลับ
    
    result = chain.invoke({"response": response, "question": question})
    # print(result)
    
    return result


st.title("Pizza Agent🍕")

with st.sidebar:
    st.header('Setting')

if query := st.chat_input("Ask your question"):
    st.chat_message("User").write(query)

    response = call_agent(query)
    st.chat_message("Pizza Agent").write(response)