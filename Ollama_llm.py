from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st

st.title("Wilma's Chat Bot")
input_txt=st.text_input("please enter your queries here...")

prompt=ChatPromptTemplate.from_messages(
    [("system","you are a helpful AI assistant.Your name is Wilma's Assistant"),
     ("user","user query:{query}")
    ])

llm=Ollama(model="gemma3:1b")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_txt:
    st.write(chain.invoke({"query":input_txt}))