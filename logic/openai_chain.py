from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate
#from langchain.globals import set_debug

#set_debug(True )

st.title("Find your Answer")

llm=ChatOllama(model="mistral")

country=st.text_input("Enter your country")

prompt_template = PromptTemplate.from_template("What is the capital of {country}")

chain = prompt_template | llm

if country:
    response=chain.invoke({"country":country})
    st.write(response.content)


