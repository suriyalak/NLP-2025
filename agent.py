"""
Author : Tim Ruscica
Source : https://github.com/techwithtim/LocalAIAgentWithRAG

Modifyed by : Suriyalak
date : 29 Jan 2026
"""

from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

model = OllamaLLM(model="llama3.2")

template = """
You are an exeprt in answering questions about a pizza restaurant

Here are some relevant reviews: {reviews}

Here is the question to answer: {question}
"""
prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

def ask_pizza_bot(question):
    reviews = retriever.invoke(question)
    return reviews

# def ask_pizza_bot(question):
#     result = []

#     reviews = retriever.stream(question)
# #     result = chain.invoke({"reviews": reviews, "question": question})
# #     print(result)