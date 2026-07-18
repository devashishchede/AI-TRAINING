from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Creating the Prompt
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant. Please respond to the questions asked"),
        ("user", "Question: {question}"),
    ]
)

# Streamlit Framework
st.title("My GPT")
input_text = st.text_input("What question do you have for me?")

# Ollama Framework with gemma2:2b LLM Model
llm = Ollama(model="gemma2:2b")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

# GPT OUTPUT
if input_text:
    st.write(chain.invoke({"question": input_text}))
