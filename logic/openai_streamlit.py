from langchain_community.chat_models import ChatOllama
import streamlit as st
from langchain_core.prompts import PromptTemplate
#from langchain.globals import set_debug

#set_debug(True )

st.title("Find your Answer")

llm=ChatOllama(model="mistral")

country=st.text_input("Enter your country")
state =st.text_input("Enter your state")
prompt_template = PromptTemplate.from_template("What is the capital of {country} , also what is the capital of {state}")

if country:
    formatted_prompt=prompt_template.format(country=country,state=state)
    response=llm.invoke(formatted_prompt)
    st.write(response.content)


